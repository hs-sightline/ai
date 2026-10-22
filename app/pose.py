"""Official OpenCV Zoo MediaPipe models; extract visible body joints on CPU."""
import math
import threading
import time
from pathlib import Path
import cv2
import numpy as np
from .vendor.mp_persondet import MPPersonDet
from .vendor.mp_pose import MPPose
from .incidents import iou

ROOT=Path(__file__).resolve().parents[1]
EDGES=[(11,12),(11,13),(13,15),(12,14),(14,16),(11,23),(12,24),(23,24),(23,25),(25,27),(24,26),(26,28)]


class PoseEngine:
    def __init__(self):
        self.lock=threading.RLock();self.people=None;self.pose=None;self.last_ms=None

    def info(self):
        return {'id':'OpenCV-Zoo/MediaPipe-Pose','name':'MediaPipe Pose','installed':all((ROOT/'models'/'pose'/n).is_file() for n in ['pose.onnx','person.onnx']),
                'ready':self.pose is not None,'device':'CPU','max_people':3,'license':'Apache-2.0','last_ms':self.last_ms}

    def load(self):
        with self.lock:
            if self.pose is None:
                if not self.info()['installed']:raise RuntimeError('자세 모델이 없습니다. setup.ps1을 실행해 주세요.')
                self.people=MPPersonDet(str(ROOT/'models'/'pose'/'person.onnx'),scoreThreshold=.5,backendId=cv2.dnn.DNN_BACKEND_OPENCV,targetId=cv2.dnn.DNN_TARGET_CPU)
                self.pose=MPPose(str(ROOT/'models'/'pose'/'pose.onnx'),confThreshold=.6,backendId=cv2.dnn.DNN_BACKEND_OPENCV,targetId=cv2.dnn.DNN_TARGET_CPU)
            return self.info()

    def extract(self,bgr):
        start=time.perf_counter();h,w=bgr.shape[:2]
        with self.lock:
            self.load();people=self.people.infer(bgr)
            people=sorted(people,key=lambda p:float(p[-1]),reverse=True)
            result=[];invalid=0
            for person in people[:3]:
                try:
                    raw=self.pose.infer(bgr,person.copy())
                    if raw is None:continue
                    _,points,_,_,_,confidence=raw
                    points=points[:33]
                    if not np.isfinite(points).all():continue
                    quality=np.minimum(points[:,3],points[:,4])
                    core=[11,12,23,24]
                    if min(quality[core])<.5:continue
                    shoulder=(points[11,:2]+points[12,:2])/2
                    hip=(points[23,:2]+points[24,:2])/2
                    angle=math.degrees(math.atan2(abs(hip[0]-shoulder[0]),abs(hip[1]-shoulder[1])+1e-6))
                    visible=points[quality>.5,:2]
                    low=visible.min(axis=0);high=visible.max(axis=0)
                    if min(high-low)<10:continue
                    box=[float(np.clip(low[0]/w,0,1)),float(np.clip(low[1]/h,0,1)),float(np.clip(high[0]/w,0,1)),float(np.clip(high[1]/h,0,1))]
                    if any(iou(box,existing['box'])>.6 for existing in result):continue
                    joints=[[round(float(p[0]/w),5),round(float(p[1]/h),5),round(float(q),3)] for p,q in zip(points,quality)]
                    result.append({'box':box,'landmarks':joints,'confidence':round(float(confidence),3),
                        'features':{'angle':round(angle,1),'hip_y':float(hip[1]/h),'shoulder_y':float(shoulder[1]/h),
                        'height':float((high[1]-low[1])/h),'width_ratio':float((high[0]-low[0])/max(1,high[1]-low[1])),
                        'upright':bool(angle<30 and shoulder[1]<hip[1]),'horizontal':bool(angle>60)}})
                except (cv2.error,ValueError,IndexError):
                    invalid+=1
            self.last_ms=round((time.perf_counter()-start)*1000,1)
            return {'poses':result,'inference_ms':self.last_ms,'limited':len(people)>3,'invalid':invalid}


pose_engine=PoseEngine()


def merge_people(detections,poses):
    """Match body boxes one-to-one, then include people visible only to the pose model."""
    merged=[{**d,'source':'nanodet'} for d in detections]
    pairs=[]
    for pindex,p in enumerate(poses):
        for dindex,d in enumerate(detections):
            if d['class_id']!=0:continue
            overlap=iou(p['box'],d['box'])
            if overlap>.12:pairs.append((overlap,pindex,dindex))
    matched_poses=set();matched_detections=set()
    for _,pindex,dindex in sorted(pairs,reverse=True):
        if pindex not in matched_poses and dindex not in matched_detections:
            matched_poses.add(pindex);matched_detections.add(dindex)
    for index,p in enumerate(poses):
        if index not in matched_poses:
            merged.append({'class_id':0,'label':'사람','score':p['confidence'],'box':p['box'],'source':'pose'})
    return merged
