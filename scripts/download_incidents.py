"""Install the two pinned OpenCV Zoo pose models; code/licenses ship with the app."""
import hashlib,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FILES=[('pose.onnx','pose_estimation_mediapipe/pose_estimation_mediapipe_2023mar.onnx','9d89c599319a18fb7d2e28451a883476164543182bafca5f09eb2cf767ed2f3f'),
       ('person.onnx','person_detection_mediapipe/person_detection_mediapipe_2023mar.onnx','47fd5599d6fa17608f03e0eb0ae230baa6e597d7e8a2c8199fe00abea55a701f')]


def download():
    folder=ROOT/'models'/'pose';folder.mkdir(parents=True,exist_ok=True)
    for name,source,sha in FILES:
        path=folder/name
        if path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest()==sha:
            print(name,'already verified');continue
        partial=path.with_suffix('.onnx.partial')
        try:
            url='https://media.githubusercontent.com/media/opencv/opencv_zoo/main/models/'+source
            with urllib.request.urlopen(url,timeout=90) as response,partial.open('wb') as dest:
                while chunk:=response.read(1024*1024):dest.write(chunk)
            if hashlib.sha256(partial.read_bytes()).hexdigest()!=sha:raise RuntimeError('Model checksum mismatch: '+name)
            partial.replace(path);print(name,'installed and verified')
        finally:
            if partial.exists():partial.unlink()

if __name__=='__main__':download()
