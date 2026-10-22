"""Actual HTTP integration: pose event -> evidence -> speech query -> VLM description."""
import concurrent.futures,json,statistics,time
from pathlib import Path
import cv2,httpx
ROOT=Path(__file__).resolve().parents[1]
BASE='http://127.0.0.1:8766'
client=httpx.Client(base_url=BASE,timeout=30)
summary={}


def request(method,url,**kwargs):
    response=client.request(method,url,**kwargs);response.raise_for_status();return response.json()


def speech_roundtrip(wav,session_id):
    with httpx.Client(base_url=BASE,timeout=60) as c:
        start=time.monotonic()
        response=c.post('/api/speech/transcribe',files={'file':('query.wav',wav,'audio/wav')});response.raise_for_status();stt=response.json()
        response=c.post('/api/assistant/query',json={'question':stt['text'],'session_id':session_id});response.raise_for_status();answer=response.json()
        response=c.post('/api/speech/synthesize',json={'text':answer['answer']});response.raise_for_status();assert response.content[:4]==b'RIFF'
        return {'transcription':stt,'answer':answer,'total_seconds':round(time.monotonic()-start,2),'tts_bytes':len(response.content)}


def play_video(name,with_speech=False):
    session=request('POST','/api/live/sessions',json={'source':'file','location':'통합검사 · '+name,'detect_falls':True,'detect_presence':False})['id']
    cap=cv2.VideoCapture(str(ROOT/'samples'/f'{name}.mp4'));assert cap.isOpened()
    duration=cap.get(cv2.CAP_PROP_FRAME_COUNT)/cap.get(cv2.CAP_PROP_FPS)
    started=time.monotonic();times=[];latencies=[];events={};ack='';seq=0;future=None
    pool=concurrent.futures.ThreadPoolExecutor(max_workers=1)
    try:
        while True:
            now=time.monotonic();source_time=now-started
            if source_time>=duration:break
            cap.set(cv2.CAP_PROP_POS_MSEC,source_time*1000);ok,frame=cap.read()
            if not ok:break
            h,w=frame.shape[:2];scale=min(1,640/max(w,h));frame=cv2.resize(frame,(round(w*scale),round(h*scale)))
            ok,encoded=cv2.imencode('.jpg',frame,[cv2.IMWRITE_JPEG_QUALITY,82]);assert ok
            data=request('POST',f'/api/live/sessions/{session}/frames',files={'file':('frame.jpg',encoded.tobytes(),'image/jpeg')},
                         data={'seq':seq,'source_time':source_time,'event_ack':ack})
            assert data['pose_error'] is None,data
            seq+=1;times.append(time.monotonic());latencies.append((times[-1]-now)*1000)
            for item in data['events']:events[item['id']]=item;ack=item['id']
            if with_speech and source_time>1 and future is None:
                future=pool.submit(speech_roundtrip,(ROOT/'data'/'speech-check.wav').read_bytes(),session)
            time.sleep(max(0,.2-(time.monotonic()-now)))
        speech_result=future.result(timeout=60) if future else None
        measured={'frames':len(times),'processed_fps':round((len(times)-1)/(times[-1]-times[0]),2),'median_roundtrip_ms':round(statistics.median(latencies),1),
                  'max_roundtrip_ms':round(max(latencies),1),'events':[{'id':i['id'],'kind':i['analysis']['event_kind'],'frames':i['analysis']['frame_count'],'source_time':i['analysis']['live']['source_time']} for i in events.values()]}
        if speech_result:measured['speech']=speech_result
        summary[name]=measured;print(json.dumps({name:measured},ensure_ascii=True),flush=True)
        return session,list(events.values())
    except Exception:
        request('DELETE',f'/api/live/sessions/{session}');raise
    finally:cap.release();pool.shutdown()

session,events=play_video('staged-fall',True)
fall=[i for i in events if i['analysis']['event_kind']=='fall_candidate'];assert len(fall)==1,events
item=fall[0];assert item['analysis']['frame_count']==3
stamps=[f['timestamp'] for f in item['analysis']['frames']];assert stamps==sorted(stamps)
for f in item['analysis']['frames']:assert client.get(f"/api/media/{item['id']}/{f['name']}").status_code==200
request('DELETE',f'/api/live/sessions/{session}')
job_id=request('POST',f'/api/live/sessions/{session}/describe',json={'event_id':item['id']})['job_id']
session,events=play_video('lying-on-bed')
assert not [i for i in events if i['analysis']['event_kind']=='fall_candidate'],events
request('DELETE',f'/api/live/sessions/{session}')
for _ in range(90):
    job=request('GET','/api/jobs/'+job_id)
    if job['status']=='completed':break
    if job['status']=='failed':raise RuntimeError(job)
    time.sleep(1)
assert job['status']=='completed',job
# Controlled occupancy stream: a real video frame repeated, only to verify the timer.
presence_session=request('POST','/api/live/sessions',json={'source':'file','location':'통합검사 · 정지장면 연속 입력','detect_falls':False,'detect_presence':True,'presence_seconds':5})['id']
cap=cv2.VideoCapture(str(ROOT/'samples'/'staged-fall.mp4'));ok,still=cap.read();cap.release();assert ok
h,w=still.shape[:2];still=cv2.resize(still,(640,round(h*640/w)));ok,raw=cv2.imencode('.jpg',still);assert ok
start=time.monotonic();presence_events={};ack=''
try:
    for seq in range(34):
        before=time.monotonic()
        data=request('POST',f'/api/live/sessions/{presence_session}/frames',files={'file':('frame.jpg',raw.tobytes(),'image/jpeg')},data={'seq':seq,'source_time':before-start,'event_ack':ack})
        for event in data['events']:presence_events[event['id']]=event;ack=event['id']
        time.sleep(max(0,.2-(time.monotonic()-before)))
    assert sum(event['analysis']['event_kind']=='long_presence' for event in presence_events.values())==1,presence_events
    summary['long_presence']={'events':1,'input':'Controlled repeated still from a real video, not a field test'}
finally:request('DELETE',f'/api/live/sessions/{presence_session}')

summary['description']=job['result']['analysis']['description']
query=request('POST','/api/assistant/query',json={'question':'최근 낙상 후보 보여줘'})
assert any(r['id']==item['id'] for r in query['records'])
summary['fall_query']=query
assert request('GET','/api/assistant/tools')['suda_connected'] is False
(ROOT/'data'/'incident-smoke-results.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
print('INCIDENT + KOREAN VOICE + VLM INTEGRATION PASSED',flush=True)
client.close()
