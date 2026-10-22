import hashlib,json,urllib.request
from pathlib import Path
root=Path.cwd()
targets=[
('https://media.githubusercontent.com/media/opencv/opencv_zoo/main/models/pose_estimation_mediapipe/pose_estimation_mediapipe_2023mar.onnx','models/pose/pose.onnx','9d89c599319a18fb7d2e28451a883476164543182bafca5f09eb2cf767ed2f3f'),
('https://raw.githubusercontent.com/opencv/opencv_zoo/main/models/pose_estimation_mediapipe/LICENSE','app/vendor/POSE-LICENSE',None),
('https://raw.githubusercontent.com/opencv/opencv_zoo/main/models/pose_estimation_mediapipe/mp_pose.py','data/pose-reference.py',None),
('https://raw.githubusercontent.com/ekramalam/GMDCSA24-A-Dataset-for-Human-Fall-Detection-in-Videos/master/Subject%202/Fall/01.mp4','samples/staged-fall.mp4',None),
('https://raw.githubusercontent.com/ekramalam/GMDCSA24-A-Dataset-for-Human-Fall-Detection-in-Videos/master/Subject%202/ADL/03.mp4','samples/lying-on-bed.mp4',None),
]
for url,relative,checksum in targets:
    dest=root/relative;dest.parent.mkdir(parents=True,exist_ok=True)
    if not dest.exists():
        with urllib.request.urlopen(url,timeout=90) as source:raw=source.read()
        if checksum:assert hashlib.sha256(raw).hexdigest()==checksum
        dest.write_bytes(raw)
    print(relative,dest.stat().st_size,flush=True)
