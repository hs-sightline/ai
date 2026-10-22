import json,sys,time
from pathlib import Path
import cv2
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from app.pose import pose_engine
cv2.setNumThreads(3)
for name in ['staged-fall','lying-on-bed']:
    cap=cv2.VideoCapture('samples/'+name+'.mp4');fps=cap.get(cv2.CAP_PROP_FPS);duration=cap.get(cv2.CAP_PROP_FRAME_COUNT)/fps
    rows=[]
    for i in range(int(duration*5)):
        sec=i/5;cap.set(cv2.CAP_PROP_POS_MSEC,sec*1000);ok,frame=cap.read()
        if not ok:break
        h,w=frame.shape[:2];frame=cv2.resize(frame,(640,round(h*640/w)))
        result=pose_engine.extract(frame)
        rows.append({'t':sec,**result})
        print(name,sec,[(p['features']['angle'],round(p['features']['hip_y'],2),round(p['features']['height'],2)) for p in result['poses']],result['inference_ms'],flush=True)
    Path('data/'+name+'-poses.json').write_text(json.dumps(rows),encoding='utf-8');cap.release()
