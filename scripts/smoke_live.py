"""Real NanoDet + real SmolVLM2 HTTP smoke; never writes into user records."""
import json
import statistics
import time
from pathlib import Path
import cv2
import httpx
ROOT=Path(__file__).resolve().parents[1]
client=httpx.Client(base_url='http://127.0.0.1:8766',timeout=20)


def request(method,path,**kwargs):
    r=client.request(method,path,**kwargs);r.raise_for_status();return r.json()


def encode(frame):
    h,w=frame.shape[:2];scale=min(1,640/max(w,h))
    frame=cv2.resize(frame,(round(w*scale),round(h*scale)))
    ok,data=cv2.imencode('.jpg',frame,[cv2.IMWRITE_JPEG_QUALITY,82]);assert ok
    return data.tobytes()


def stats(times,latencies):
    return {'frames':len(times),'processed_fps':round((len(times)-1)/(times[-1]-times[0]),2) if len(times)>1 else 0,
            'median_roundtrip_ms':round(statistics.median(latencies),1),'max_roundtrip_ms':round(max(latencies),1)}


request('GET','/api/health')
result={}
session=request('POST','/api/live/sessions',json={'source':'file','location':'통합검사 · 실제 영상'})['id']
cap=cv2.VideoCapture(str(ROOT/'samples'/'activity.mp4'));assert cap.isOpened()
started=time.monotonic();times=[];latencies=[];detections=0
try:
    for seq in range(50):
        target=started+seq*.2
        time.sleep(max(0,target-time.monotonic()))
        source_time=time.monotonic()-started
        if source_time>=10:break
        cap.set(cv2.CAP_PROP_POS_MSEC,source_time*1000);ok,frame=cap.read()
        if not ok:break
        before=time.monotonic()
        data=request('POST',f'/api/live/sessions/{session}/frames',files={'file':('frame.jpg',encode(frame),'image/jpeg')},data={'seq':seq,'source_time':source_time})
        times.append(time.monotonic());latencies.append((times[-1]-before)*1000);detections+=len(data['detections'])
    result['real_video']={**stats(times,latencies),'detections':detections,'input':'samples/activity.mp4, wall-clock paced 1x playback'}
    print(json.dumps(result['real_video']),flush=True)
finally:
    cap.release();request('DELETE',f'/api/live/sessions/{session}')

session=request('POST','/api/live/sessions',json={'source':'file','location':'통합검사 · 정지 사진 반복','dwell_seconds':2})['id']
raw=encode(cv2.imread(str(ROOT/'samples'/'street.jpg')))
started=time.monotonic();times=[];latencies=[];during_times=[];during_latencies=[];event_ids=[];job_id=None;job=None
try:
    for seq in range(700):
        before=time.monotonic();source_time=before-started
        data=request('POST',f'/api/live/sessions/{session}/frames',files={'file':('frame.jpg',raw,'image/jpeg')},data={'seq':seq,'source_time':source_time})
        received=time.monotonic();times.append(received);latencies.append((received-before)*1000)
        if job_id:during_times.append(received);during_latencies.append((received-before)*1000)
        if data['event']:
            event_ids.append(data['event']['id'])
            if not job_id:
                task=request('POST',f'/api/live/sessions/{session}/describe',json={'event_id':event_ids[0]});job_id=task['job_id']
                print('Actual VLM job submitted; continuing detector frames.',flush=True)
        if job_id and seq%5==0:
            job=request('GET',f'/api/jobs/{job_id}')
            if job['status']=='failed':raise AssertionError(job)
            if job['status']=='completed':break
        if source_time>130:raise AssertionError('Real VLM job timed out')
        time.sleep(max(0,.2-(time.monotonic()-before)))
    assert job and job['status']=='completed',job
    assert len(event_ids)==1,event_ids
    assert len(during_times)>=3
    item=job['result'];assert item['analysis']['description']['model'].startswith('HuggingFaceTB/')
    assert item['analysis']['live']['config']['source']=='file'
    assert item['status']=='unreviewed'
    response=client.get(f"/api/media/{item['id']}/frame-0.jpg");assert response.status_code==200
    result['rule_and_concurrent_vlm']={**stats(times,latencies),'input':'Repeated real street photograph, only for occupancy-rule continuity test; NOT a live camera',
        'events':len(event_ids),'vlm_description':item['analysis']['description'],
        'detector_while_vlm':stats(during_times,during_latencies),'record_id':item['id']}
    print(json.dumps(result['rule_and_concurrent_vlm'],ensure_ascii=True),flush=True)
finally:
    request('DELETE',f'/api/live/sessions/{session}');client.close()
(ROOT/'data'/'live-smoke-results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print('REAL LIVE PIPELINE CHECK PASSED',flush=True)
