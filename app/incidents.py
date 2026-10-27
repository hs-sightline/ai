"""Temporal pose rules produce review candidates, never a learned danger verdict."""
import math
from collections import deque

LYING_SECONDS=2.0
# Matches the 1.5s frame-gap reset in live.py so a brief pose dropout does not split one person.
TRACK_KEEP_SECONDS=1.5
LABELS={'zone_occupancy':'구역 내 사람 감지','fall_candidate':'낙상 후보','long_presence':'장기 체류 후보'}


def iou(a,b):
    overlap=max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]))
    return overlap/max(1e-8,(a[2]-a[0])*(a[3]-a[1])+(b[2]-b[0])*(b[3]-b[1])-overlap)


class IncidentTracker:
    def __init__(self,config):
        self.config=config;self.tracks={};self.counter=0;self.last_time=None;self.debug=[];self.dropped=[]

    def reset(self):
        self.tracks={};self.last_time=None

    def fresh(self,pose,t):
        self.counter+=1
        return {'id':f'T{self.counter:03d}','box':pose['box'],'last_seen':t,'history':deque(maxlen=40),
                'upright_since':None,'reference':None,'fall_since':None,'fall_evidence':None,
                'fall_saved':False,'standing_again':None,'zone_since':None,'presence_saved':False}

    def update(self,poses,t):
        if self.last_time is not None and (t<=self.last_time or t-self.last_time>1.5):self.reset()
        self.last_time=t
        self.dropped=[key for key,v in self.tracks.items() if t-v['last_seen']>TRACK_KEEP_SECONDS]
        self.tracks={key:v for key,v in self.tracks.items() if t-v['last_seen']<=TRACK_KEEP_SECONDS}
        pairs=[];alternatives={};competitors={}
        for index,pose in enumerate(poses):
            a=pose['box'];cx=(a[0]+a[2])/2;cy=(a[1]+a[3])/2
            for key,track in self.tracks.items():
                b=track['box'];distance=math.hypot(cx-(b[0]+b[2])/2,cy-(b[1]+b[3])/2)
                scale=max(.1,math.hypot(b[2]-b[0],b[3]-b[1]));overlap=iou(a,b)
                if overlap>.05 or distance/scale<.7:
                    score=1-overlap+.35*distance/scale
                    pairs.append((score,index,key));alternatives.setdefault(index,[]).append(score)
                    competitors.setdefault(key,set()).add(index)
        matches={};used=set()
        for _,index,key in sorted(pairs):
            if index not in matches and key not in used:matches[index]=key;used.add(key)
        events=[];visible=[];self.debug=[]
        for index,pose in enumerate(poses):
            choices=sorted(alternatives.get(index,[]));ambiguous=len(choices)>1 and choices[1]-choices[0]<.12
            key=matches.get(index)
            # One old trajectory plausibly matching two bodies cannot provide identity continuity.
            ambiguous = ambiguous or (key is not None and len(competitors.get(key, [])) > 1)
            track=self.tracks.get(key) if key and not ambiguous else None
            if ambiguous and key:
                self.tracks.pop(key,None)
            new_track=track is None
            if track is None:track=self.fresh(pose,t)
            self.tracks[track['id']]=track;track['box']=pose['box'];track['last_seen']=t
            f=pose['features'];track['history'].append({'t':t,**f})
            posture='standing' if f['upright'] else 'horizontal' if f['horizontal'] else 'changing'
            if ambiguous:posture='uncertain'
            if f['upright']:
                if track['upright_since'] is None:track['upright_since']=t
                if t-track['upright_since']>=.6:track['reference']={'t':t,**f}
                track['fall_since']=None
                if track['standing_again'] is None:track['standing_again']=t
                if t-track['standing_again']>=2:track['fall_saved']=False
            else:
                track['upright_since']=None;track['standing_again']=None
            ref=track['reference']
            # Per-frame trace for field tests: why a fall did or did not start.
            row={'track':track['id'],'new':new_track,'ambiguous':ambiguous,'posture':posture,'angle':f['angle'],
                 'upright':f['upright'],'horizontal':f['horizontal'],'height':round(f['height'],3),'box':[round(v,3) for v in pose['box']]}
            if ref:
                height=max(.05,ref['height']);age=t-ref['t']
                row.update(ref_age=round(age,2),hip_drop=round((f['hip_y']-ref['hip_y'])/height,3),
                           shoulder_drop=round((f['shoulder_y']-ref['shoulder_y'])/height,3),
                           hip_rate=round((f['hip_y']-ref['hip_y'])/height/max(age,1e-3),3))
            self.debug.append(row)
            x1,y1,x2,y2=self.config.roi
            ankles=[pose['landmarks'][i] for i in (27,28) if pose['landmarks'][i][2]>=.5]
            if ankles:foot=(sum(p[0] for p in ankles)/len(ankles),max(p[1] for p in ankles))
            else:foot=((pose['box'][0]+pose['box'][2])/2,pose['box'][3])
            inside=x1<=foot[0]<=x2 and y1<=foot[1]<=y2
            # Lying in the zone is itself the candidate; a seen upright-to-horizontal drop is extra evidence only.
            if self.config.detect_falls and not track['fall_saved'] and not ambiguous and inside and f['horizontal']:
                if track['fall_since'] is None:
                    track['fall_since']=t;track['fall_evidence']={'horizontal_at':t}
                if 'transition_at' not in track['fall_evidence']:
                    if ref and .1<t-ref['t']<=2.5:
                        height=max(.05,ref['height']);hip_drop=(f['hip_y']-ref['hip_y'])/height
                        shoulder_drop=(f['shoulder_y']-ref['shoulder_y'])/height
                        if hip_drop>=.20 and shoulder_drop>=.20 and hip_drop/(t-ref['t'])>=.18:
                            track['fall_evidence'].update(upright_at=ref['t'],transition_at=t,hip_drop_body_heights=round(hip_drop,2),
                                shoulder_drop_body_heights=round(shoulder_drop,2),torso_angle=f['angle'])
                if t-track['fall_since']>=LYING_SECONDS:
                    evidence={**track['fall_evidence'],'horizontal_seconds':round(t-track['fall_since'],1)}
                    if 'transition_at' in evidence:
                        text='서 있던 자세에서 어깨와 골반이 빠르게 내려간 뒤, 수평에 가까운 몸통 자세가 이어졌습니다. 낙상 후보로 기록했으며 실제 장면 확인이 필요합니다.'
                    else:
                        text=f'바닥에 누운 것처럼 수평에 가까운 몸통 자세가 {LYING_SECONDS:g}초 이상 이어졌습니다. 넘어지는 순간은 확인하지 못했습니다. 낙상 후보로 기록했으며 실제 장면 확인이 필요합니다.'
                    events.append({'kind':'fall_candidate','track_id':track['id'],'label':LABELS['fall_candidate'],'text':text,'evidence':evidence})
                    track['fall_saved']=True
            elif not track['fall_saved']:track['fall_since']=None
            if inside and not ambiguous:
                if track['zone_since'] is None:track['zone_since']=t
                if self.config.detect_presence and not track['presence_saved'] and t-track['zone_since']>=self.config.presence_seconds:
                    events.append({'kind':'long_presence','track_id':track['id'],'label':LABELS['long_presence'],
                        'text':f"지정 구역에서 같은 임시 추적 대상으로 연결된 자세가 {self.config.presence_seconds:g}초 이상 관측됐습니다. 장기 체류 후보이며 신원이나 의도를 판정하지 않습니다.",
                        'evidence':{'observed_seconds':round(t-track['zone_since'],1)}})
                    track['presence_saved']=True
            else:track['zone_since']=None;track['presence_saved']=False
            if track['fall_saved']:posture='fall_candidate'
            elif track['fall_since'] is not None:posture='fall_checking'
            row['state']=posture;row['fall_since']=track['fall_since'] is not None
            pose.update(track_id=track['id'],posture=posture,zone_seconds=round(t-track['zone_since'],1) if track['zone_since'] is not None else 0)
            visible.append(pose)
        return visible,events

    def rollback(self,event):
        track=self.tracks.get(event.get('track_id'))
        if track:
            if event['kind']=='fall_candidate':track['fall_saved']=False
            elif event['kind']=='long_presence':track['presence_saved']=False
