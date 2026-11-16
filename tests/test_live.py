import io
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image
from fastapi import HTTPException
from fastapi.testclient import TestClient
import app.main as server
from app.live import LiveConfig, LiveManager, OccupancyRule, decode_frame


TRACE_TEMP=tempfile.TemporaryDirectory()
TRACE_PATCH=patch('app.live.TRACE_DIR',Path(TRACE_TEMP.name))


def setUpModule():
    # Keep test frames out of the real field-test trace in data/logs.
    TRACE_PATCH.start()


def tearDownModule():
    TRACE_PATCH.stop();TRACE_TEMP.cleanup()


def person(x=.5, y=.8):
    return {"class_id": 0, "box": [x-.1, .1, x+.1, y], "score": .8, "label": "사람"}


def jpeg():
    buf=io.BytesIO()
    Image.new('RGB',(160,100),'gray').save(buf,format='JPEG')
    return buf.getvalue()


class RuleTests(unittest.TestCase):
    def test_footpoint_and_class(self):
        rule=OccupancyRule(LiveConfig(roi=[.25,.25,.75,1]))
        objects=[person(.1),person(.5),person(.5,.2),{**person(), 'class_id':5}]
        result=rule.update(objects,0)
        self.assertEqual(result['people_in_zone'],1)
        self.assertEqual([o['in_zone'] for o in objects],[False,True,False,False])

    def test_one_event_per_episode_and_reentry(self):
        rule=OccupancyRule(LiveConfig(dwell_seconds=2))
        events=[rule.update([person()],t)['triggered'] for t in [0,.5,1,1.5,2,2.5,3]]
        self.assertEqual(events,[False,False,False,False,True,False,False])
        for t in [3.2,3.7,4.3]: rule.update([],t)
        self.assertFalse(rule.latched)
        self.assertFalse(rule.update([person()],4.5)['triggered'])
        for t in [5,5.5,6]:rule.update([person()],t)
        self.assertTrue(rule.update([person()],6.5)['triggered'])

    def test_gap_and_missing_detection_reset_qualification(self):
        rule=OccupancyRule(LiveConfig())
        for t in [0,.5,1]:rule.update([person()],t)
        self.assertEqual(rule.update([person()],4)['elapsed'],0)
        rule.update([],4.2)
        rule.update([],4.8)
        self.assertEqual(rule.update([person()],5)['elapsed'],0)
        rule.update([person()],5.2)
        self.assertEqual(rule.update([person()],4)['elapsed'],0)

    def test_config_and_jpeg_validation(self):
        for roi in [[0,0,0,1],[0,0,2,1],[float('nan'),0,1,1]]:
            with self.assertRaises(ValueError):LiveConfig(roi=roi)
        for raw in [b'garbage',b'',b'x'*(1024*1024+1)]:
            with self.assertRaises(HTTPException):decode_frame(raw)
        buf=io.BytesIO();Image.new('RGB',(160,100)).save(buf,format='PNG')
        with self.assertRaises(HTTPException):decode_frame(buf.getvalue())
        self.assertEqual(decode_frame(jpeg()).shape,(100,160,3))

    def test_stopped_session_cannot_save_inflight_frame(self):
        manager=LiveManager();session=manager.start(LiveConfig())
        entered=threading.Event();release=threading.Event();errors=[];saved=[]
        def detect(frame):
            entered.set();release.wait(5)
            return {'detections':[person()],'inference_ms':1,'width':160,'height':100}
        def process():
            try:manager.process(session['id'],jpeg(),1,0,lambda snap:saved.append(snap))
            except HTTPException as exc:errors.append(exc.status_code)
        with patch('app.live.detector.detect',side_effect=detect):
            thread=threading.Thread(target=process);thread.start();self.assertTrue(entered.wait(2))
            with self.assertRaises(HTTPException) as busy:manager.process(session['id'],jpeg(),2,1,lambda snap:None)
            self.assertEqual(busy.exception.status_code,429)
            manager.stop(session['id']);new=manager.start(LiveConfig());release.set();thread.join(5)
        self.assertEqual(errors,[410]);self.assertEqual(saved,[])
        self.assertNotEqual(session['id'],new['id'])

    def test_seek_and_out_of_order_frames(self):
        manager=LiveManager();session=manager.start(LiveConfig())
        fixture={'detections':[person()],'inference_ms':1,'width':160,'height':100}
        with patch('app.live.detector.detect',return_value=fixture):
            manager.process(session['id'],jpeg(),1,4,lambda snap:None)
            result=manager.process(session['id'],jpeg(),2,1,lambda snap:None)
            self.assertEqual(result['rule']['elapsed'],0)
            with self.assertRaises(HTTPException) as old:manager.process(session['id'],jpeg(),1,2,lambda snap:None)
            self.assertEqual(old.exception.status_code,409)

    def test_zone_occupancy_is_shown_but_not_saved_by_default(self):
        manager=LiveManager();session=manager.start(LiveConfig())
        fixture={'detections':[person()],'inference_ms':1,'width':160,'height':100}
        with patch('app.live.detector.detect',return_value=fixture), patch('app.live.time.monotonic',return_value=10) as clock:
            for seq,(now,source_time) in enumerate([(10,0),(11,1),(12.1,2.1)],1):
                clock.return_value=now
                result=manager.process(session['id'],jpeg(),seq,source_time,lambda snap:self.fail('zone saved while recording is off'))
        self.assertEqual(result['rule']['state'],'detected');self.assertEqual(result['rule']['people_in_zone'],1)
        self.assertIsNone(result['event']);self.assertEqual(result['events'],[])

    def test_save_failure_retries_and_event_replays_until_acknowledged(self):
        manager=LiveManager();session=manager.start(LiveConfig(record_zone=True))
        fixture={'detections':[person()],'inference_ms':1,'width':160,'height':100}
        saved={'id':'a'*32}
        with patch('app.live.detector.detect',return_value=fixture), patch('app.live.time.monotonic',return_value=10) as clock:
            manager.process(session['id'],jpeg(),1,0,lambda snap:saved)
            clock.return_value=11
            manager.process(session['id'],jpeg(),2,1,lambda snap:saved)
            clock.return_value=12.1
            def fail(snapshot):raise OSError('test: disk unavailable')
            with self.assertRaises(OSError):manager.process(session['id'],jpeg(),3,2.1,fail)
            self.assertFalse(manager.session['rule'].latched)
            clock.return_value=12.3
            result=manager.process(session['id'],jpeg(),4,2.3,lambda snap:saved)
            self.assertEqual(result['event'],saved)
            clock.return_value=12.5
            result=manager.process(session['id'],jpeg(),5,2.5,lambda snap:self.fail('duplicate event'))
            self.assertIsNone(result['event']);self.assertEqual(result['events'],[saved])
            clock.return_value=12.7
            result=manager.process(session['id'],jpeg(),6,2.7,lambda snap:self.fail('duplicate event'),saved['id'])
            self.assertEqual(result['events'],[])


class LiveApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory();root=Path(cls.temp.name)
        cls.patches=[patch.object(server,'DATA',root),patch.object(server,'MEDIA',root/'media'),patch.object(server,'DB',root/'test.db')]
        for p in cls.patches:p.start()
        cls.context=TestClient(server.app);cls.client=cls.context.__enter__()

    @classmethod
    def tearDownClass(cls):
        cls.context.__exit__(None,None,None)
        for p in cls.patches:p.stop()
        cls.temp.cleanup()

    def test_session_lifecycle_and_invalid_requests(self):
        c=self.client
        self.assertEqual(c.post('/api/live/sessions',json={'source':'rtsp'}).status_code,422)
        response=c.post('/api/live/sessions',json={'source':'file'});self.assertEqual(response.status_code,200)
        sid=response.json()['id']
        self.assertEqual(c.post('/api/live/sessions',json={}).status_code,409)
        self.assertEqual(c.post(f'/api/live/sessions/{sid}/describe',json={}).status_code,409)
        self.assertEqual(c.post(f'/api/live/sessions/{sid}/frames',files={'file':('x.jpg',b'bad')},data={'seq':1,'source_time':0}).status_code,400)
        self.assertEqual(c.post(f'/api/live/sessions/{sid}/frames',files={'file':('x.jpg',jpeg())},data={'seq':2,'source_time':'NaN'}).status_code,422)
        self.assertEqual(c.delete(f'/api/live/sessions/{sid}').status_code,200)
        self.assertEqual(c.post(f'/api/live/sessions/{sid}/frames',files={'file':('x.jpg',jpeg())},data={'seq':3,'source_time':1}).status_code,410)

    def test_live_snapshot_durable_review_and_description(self):
        snap={'raw':jpeg(),'session_id':'test-session','captured_at':server.now(),'source_time':12.5,
              'config':LiveConfig(source='file').model_dump(),'rule':{'people_in_zone':1},'detections':[person()],'inference_ms':81}
        item=server.save_live_snapshot(snap)
        self.assertEqual(item['status'],'unreviewed');self.assertEqual(item['analysis']['method'],'live_rule')
        self.assertEqual(self.client.get(f"/api/media/{item['id']}/frame-0.jpg").status_code,200)
        self.assertEqual(self.client.patch(f"/api/analyses/{item['id']}",json={'status':'attention','note':'확인'}).status_code,200)
        self.assertEqual(server.get_record(item['id'])['note'],'확인')
        self.assertEqual(self.client.post('/api/live/sessions/wrong/describe',json={'event_id':item['id']}).status_code,400)
        description=server.save_live_snapshot(snap,{'text':'TEST FIXTURE','seconds':1,'model':'test'})
        self.assertEqual(description['analysis']['method'],'live_description')


if __name__=='__main__':unittest.main()


def lying_pose(horizontal=True):
    points=[[.4,.5,.9] for _ in range(33)];points[27]=[.38,.9,.9];points[28]=[.42,.9,.9]
    return {'box':[.28,.1,.52,.95],'landmarks':points,'confidence':.9,'features':{'angle':80 if horizontal else 5,'hip_y':.85 if horizontal else .5,
        'shoulder_y':.8 if horizontal else .2,'height':.8,'width_ratio':2 if horizontal else .4,'upright':not horizontal,'horizontal':horizontal}}


class FallFollowupTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();root=Path(self.temp.name)
        self.patches=[patch.object(server,'DATA',root),patch.object(server,'MEDIA',root/'media'),patch.object(server,'DB',root/'test.db')]
        for p in self.patches:p.start()
        server.init_db()

    def tearDown(self):
        for p in self.patches:p.stop()
        self.temp.cleanup()

    def run_frames(self,manager,session,frames):
        detections={'detections':[person()],'inference_ms':1,'width':160,'height':100}
        with patch('app.live.detector.detect',return_value=detections), patch('app.live.time.monotonic') as clock, \
             patch('app.live.pose_engine.extract') as extract:
            for seq,(t,lying) in enumerate(frames,1):
                clock.return_value=100+t
                extract.return_value={'poses':[lying_pose(lying)],'inference_ms':1,'limited':False,'invalid':0}
                manager.process(session['id'],jpeg(),seq,t,server.save_live_snapshot)

    def fall_records(self):
        with server.connection() as conn:rows=conn.execute('SELECT * FROM analyses').fetchall()
        return [r for r in map(server.record,rows) if r['analysis'].get('event_kind')=='fall_candidate']

    def test_photo_after_detection_is_added_with_status(self):
        manager=LiveManager();session=manager.start(LiveConfig())
        frames=[(i*.2,True) for i in range(11)]+[(2.2+i*.2,False) for i in range(26)]
        self.run_frames(manager,session,frames)
        [item]=self.fall_records();analysis=item['analysis']
        self.assertEqual([f.get('label') for f in analysis['frames']],['눕기 시작','감지 시점','감지 5초 후'])
        self.assertEqual(analysis['followup']['status'],'captured')
        self.assertIn('감지 5초 뒤: 상체를 세운 자세입니다.',analysis['text'])
        self.assertTrue((server.MEDIA/item['id']/'frame-2.jpg').exists())

    def test_stopping_before_follow_up_is_recorded(self):
        manager=LiveManager();session=manager.start(LiveConfig())
        self.run_frames(manager,session,[(i*.2,True) for i in range(12)])
        manager.stop(session['id'])
        [item]=self.fall_records()
        self.assertEqual(item['analysis']['followup']['status'],'missing')
        self.assertEqual(len(item['analysis']['frames']),2)
