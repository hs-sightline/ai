import io,json,unittest,wave
from pathlib import Path
from types import SimpleNamespace
from fastapi import HTTPException
from app.incidents import IncidentTracker
from app.assistant import answer_query,intent_from_text
from app.speech import decode_audio
from app.pose import merge_people
from datetime import datetime,timedelta,timezone

ROOT=Path(__file__).resolve().parents[1]


def config():return SimpleNamespace(detect_falls=True,detect_presence=True,presence_seconds=5,roi=[0,0,1,1])


def pose(horizontal=False,hip=.5,shoulder=.2,x=.4):
    points=[[x,.5,.9] for _ in range(33)];points[27]=[x-.02,.9,.9];points[28]=[x+.02,.9,.9]
    return {'box':[x-.12,.1,x+.12,.95],'landmarks':points,'features':{'angle':80 if horizontal else 5,'hip_y':hip,'shoulder_y':shoulder,'height':.8,
        'width_ratio':2 if horizontal else .4,'upright':not horizontal,'horizontal':horizontal},'confidence':.9}


class IncidentTests(unittest.TestCase):
    def run_poses(self,times,poses):
        tracker=IncidentTracker(config());found=[]
        for t,p in zip(times,poses):
            _,events=tracker.update([p] if p else [],t);found.extend(events)
        return tracker,found

    def test_lying_two_seconds_without_seen_fall_is_a_candidate(self):
        _,events=self.run_poses([i*.2 for i in range(20)],[pose(True,.85,.8) for _ in range(20)])
        falls=[e for e in events if e['kind']=='fall_candidate']
        self.assertEqual(len(falls),1)
        self.assertNotIn('transition_at',falls[0]['evidence'])
        self.assertIn('넘어지는 순간은 확인하지 못했습니다',falls[0]['text'])

    def test_short_pose_dropout_keeps_fall_evidence(self):
        times=[i*.2 for i in range(6)]+[1.2,1.4]+[2.6,2.8,3.0,3.2,3.4]
        sequence=[pose() for _ in range(6)]+[pose(True,.85,.75) for _ in range(7)]
        _,events=self.run_poses(times,sequence)
        falls=[e for e in events if e['kind']=='fall_candidate']
        self.assertEqual(len(falls),1)
        self.assertIn('transition_at',falls[0]['evidence'])

    def test_lying_under_two_seconds_is_not_a_candidate(self):
        _,events=self.run_poses([i*.2 for i in range(10)],[pose(True,.85,.8) for _ in range(10)])
        self.assertFalse(any(e['kind']=='fall_candidate' for e in events))

    def test_lying_outside_zone_is_not_a_candidate(self):
        tracker=IncidentTracker(SimpleNamespace(detect_falls=True,detect_presence=True,presence_seconds=5,roi=[.6,0,1,1]))
        events=[]
        for i in range(20):events.extend(tracker.update([pose(True,.85,.8)],i*.2)[1])
        self.assertFalse(any(e['kind']=='fall_candidate' for e in events))

    def test_vertical_drop_alone_is_not_a_fall(self):
        _,events=self.run_poses([i*.2 for i in range(20)],[pose(False,.5+i*.015,.2+i*.015) for i in range(20)])
        self.assertFalse(any(e['kind']=='fall_candidate' for e in events))

    def test_fall_requires_history_then_transition_and_hold(self):
        times=[i*.2 for i in range(21)]
        sequence=[pose() for _ in range(6)]+[pose(True,.85,.75) for _ in range(15)]
        tracker,events=self.run_poses(times,sequence)
        self.assertEqual(sum(e['kind']=='fall_candidate' for e in events),1)
        fall=next(e for e in events if e['kind']=='fall_candidate')
        tracker.rollback(fall)
        _,retried=tracker.update([pose(True,.85,.75)],4.3)
        self.assertEqual(sum(e['kind']=='fall_candidate' for e in retried),1)

    def test_gap_does_not_bridge_upright_to_lying(self):
        times=[0,.2,.4,.6,.8,1,4,4.2,4.4,4.6,4.8,5]
        _,events=self.run_poses(times,[pose() for _ in range(6)]+[pose(True,.85,.75) for _ in range(6)])
        self.assertFalse(any(e['kind']=='fall_candidate' for e in events))

    def test_new_lying_person_cannot_inherit_another_person_history(self):
        tracker=IncidentTracker(config())
        for t in [0,.2,.4,.6,.8,1]:tracker.update([pose(x=.4)],t)
        events=[]
        for t in [1.2,1.4,1.6,1.8,2,2.2,2.4]:
            _,found=tracker.update([pose(x=.65),pose(True,.85,.75,x=.4)],t);events.extend(found)
        self.assertFalse(any(e['kind']=='fall_candidate' for e in events))

    def test_pose_people_are_matched_without_double_counting(self):
        d={'box':[.2,.1,.6,.95],'label':'사람','class_id':0,'score':.7}
        self.assertEqual(len(merge_people([d],[pose(x=.4)])),1)
        self.assertEqual(len(merge_people([], [pose(True,.85,.75)])),1)

    def test_long_presence_one_event_and_reset(self):
        tracker,events=self.run_poses([i*.2 for i in range(41)],[pose() for _ in range(41)])
        self.assertEqual(sum(e['kind']=='long_presence' for e in events),1)
        tracker.update([],9)
        _,events=tracker.update([pose()],9.2)
        self.assertEqual(events,[])

    def test_real_pose_regression_examples(self):
        # These are actual saved outputs from the official pretrained models.
        for name,expected in [('staged-fall',1),('lying-on-bed',0)]:
            path=ROOT/'data'/f'{name}-poses.json'
            if not path.exists():continue
            tracker=IncidentTracker(config());events=[]
            for frame in json.loads(path.read_text()):
                _,found=tracker.update(frame['poses'],frame['t']);events.extend(found)
            self.assertEqual(sum(e['kind']=='fall_candidate' for e in events),expected,name)


class SpeechQueryTests(unittest.TestCase):
    def test_common_korean_queries(self):
        for question,intent in [('지금 사람이 몇 명이야?','people'),('확인할 곳 알려줘','pending'),('최근 낙상 후보 보여줘','fall'),('오래 머문 사람이 있어?','presence'),('오늘 기록 알려줘','today')]:
            self.assertEqual(intent_from_text(question),intent)

    def test_stale_or_absent_scene_never_claims_zero_people(self):
        answer=answer_query('지금 사람이 몇 명이야?',[],None)
        self.assertIn('최신 영상이 없습니다',answer['answer']);self.assertNotIn('0명',answer['answer'])

    def test_current_scene_grounded_counts_and_replay_label(self):
        snapshot={'config':{'location':'A동','source':'file'},'detections':[{'class_id':0,'label':'사람'},{'class_id':0,'label':'사람'},{'class_id':2,'label':'자동차'}],
                  'rule':{'people_in_zone':1},'poses':[],'captured_at':'2026-09-10T00:00:00+00:00'}
        answer=answer_query('지금 무슨 상황이야',[],snapshot)
        self.assertIn('사람 2명',answer['answer']);self.assertIn('재생 영상',answer['answer']);self.assertFalse(answer['generated'])

    def test_empty_event_list_is_not_a_safety_assurance(self):
        answer=answer_query('낙상 후보가 있어?',[])
        self.assertEqual(answer['total'],0);self.assertIn('없었다는 뜻은 아니며',answer['answer'])

    def test_today_is_applied_to_fall_and_pending_queries(self):
        def record(days):
            return {'id':str(days),'location':'A동','status':'unreviewed','created_at':(datetime.now(timezone.utc)-timedelta(days=days)).isoformat(),
                    'analysis':{'event_kind':'fall_candidate','frames':[{'name':'frame-0.jpg'}],'source':'original.jpg','live':{'config':{'source':'file'}}}}
        for q in ['오늘 낙상 후보 보여줘','오늘 확인할 곳 알려줘']:
            answer=answer_query(q,[record(0),record(2)])
            self.assertEqual(answer['total'],1)
            self.assertEqual(answer['records'][0]['id'],'0')

    def test_audio_validation_rejects_silence_damage_and_long_audio(self):
        with self.assertRaises(HTTPException):decode_audio(b'not audio')
        for seconds in [2,21]:
            buf=io.BytesIO()
            with wave.open(buf,'wb') as wav:
                wav.setnchannels(1);wav.setsampwidth(2);wav.setframerate(16000);wav.writeframes(b'\x00\x00'*16000*seconds)
            with self.assertRaises(HTTPException) as exc:decode_audio(buf.getvalue())
            self.assertEqual(exc.exception.status_code,422 if seconds==2 else 413)


if __name__=='__main__':unittest.main()
