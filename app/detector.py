"""OpenCV Zoo NanoDet adapter. Coordinates are normalized to the source frame."""
import threading
import time
from pathlib import Path
import cv2
import numpy as np
from .vendor.nanodet import NanoDet

MODEL_PATH = Path(__file__).resolve().parents[1] / 'models' / 'nanodet' / 'nanodet.onnx'
CLASSES = ('person,bicycle,car,motorcycle,airplane,bus,train,truck,boat,traffic light,fire hydrant,stop sign,parking meter,bench,bird,cat,dog,horse,sheep,cow,elephant,bear,zebra,giraffe,backpack,umbrella,handbag,tie,suitcase,frisbee,skis,snowboard,sports ball,kite,baseball bat,baseball glove,skateboard,surfboard,tennis racket,bottle,wine glass,cup,fork,knife,spoon,bowl,banana,apple,sandwich,orange,broccoli,carrot,hot dog,pizza,donut,cake,chair,couch,potted plant,bed,dining table,toilet,tv,laptop,mouse,remote,keyboard,cell phone,microwave,oven,toaster,sink,refrigerator,book,clock,vase,scissors,teddy bear,hair drier,toothbrush').split(',')
KOREAN = {0:'사람',1:'자전거',2:'자동차',3:'오토바이',5:'버스',7:'트럭',14:'새',15:'고양이',16:'개',24:'배낭',25:'우산',26:'가방',28:'여행가방',39:'병',41:'컵',45:'그릇',56:'의자',57:'소파',58:'화분',60:'식탁',62:'TV',63:'노트북',67:'휴대폰',73:'책',74:'시계'}


class Detector:
    def __init__(self):
        self.model = None
        self.lock = threading.Lock()
        self.last_ms = None

    def info(self):
        return {'id':'OpenCV-Zoo/NanoDet-m-plus-1.5x_416','name':'NanoDet',
                'ready':self.model is not None,'installed':MODEL_PATH.is_file(),
                'device':'CPU','last_ms':self.last_ms,'license':'Apache-2.0'}

    def load(self):
        with self.lock:
            if self.model is None:
                if not MODEL_PATH.is_file():
                    raise ValueError('실시간 탐지 모델이 없습니다. setup.ps1을 실행해 주세요.')
                cv2.setNumThreads(3)
                self.model = NanoDet(str(MODEL_PATH), prob_threshold=.45, iou_threshold=.6,
                                     backend_id=cv2.dnn.DNN_BACKEND_OPENCV,
                                     target_id=cv2.dnn.DNN_TARGET_CPU)
            return self.info()

    def detect(self, bgr):
        self.load()
        started = time.perf_counter()
        height, width = bgr.shape[:2]
        scale = min(416/width,416/height)
        new_w,new_h = max(1,int(width*scale)),max(1,int(height*scale))
        left,top = (416-new_w)//2,(416-new_h)//2
        rgb = cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB)
        resized = cv2.resize(rgb,(new_w,new_h),interpolation=cv2.INTER_AREA)
        padded = np.zeros((416,416,3),dtype=np.uint8)
        padded[top:top+new_h,left:left+new_w] = resized
        with self.lock:
            predictions = self.model.infer(padded)
        detections=[]
        for x1,y1,x2,y2,score,class_id in predictions:
            cid=int(class_id)
            box=[float(np.clip((x1-left)/new_w,0,1)),float(np.clip((y1-top)/new_h,0,1)),
                 float(np.clip((x2-left)/new_w,0,1)),float(np.clip((y2-top)/new_h,0,1))]
            if box[2]<=box[0] or box[3]<=box[1]:continue
            detections.append({'class_id':cid,'label':KOREAN.get(cid,CLASSES[cid]),
                               'score':round(float(score),3),'box':[round(v,5) for v in box]})
        self.last_ms=round((time.perf_counter()-started)*1000,1)
        return {'detections':detections,'inference_ms':self.last_ms,'width':width,'height':height}


detector=Detector()
