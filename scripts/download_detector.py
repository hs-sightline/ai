"""Download the small Apache-2.0 NanoDet model, verifying its exact contents."""
import hashlib
import urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'models'/'nanodet'/'nanodet.onnx'
SHA256='4b82da9944b88577175ee23a459dce2e26e6e4be573def65b1055dc2d9720186'
URL='https://media.githubusercontent.com/media/opencv/opencv_zoo/main/models/object_detection_nanodet/object_detection_nanodet_2022nov.onnx'


def download():
    DEST.parent.mkdir(parents=True,exist_ok=True)
    if DEST.is_file() and hashlib.sha256(DEST.read_bytes()).hexdigest()==SHA256:
        print('NanoDet is already installed and verified.');return
    partial=DEST.with_suffix('.onnx.partial')
    try:
        with urllib.request.urlopen(URL,timeout=90) as source,partial.open('wb') as output:
            while chunk:=source.read(1024*1024):output.write(chunk)
        if hashlib.sha256(partial.read_bytes()).hexdigest()!=SHA256:
            raise RuntimeError('NanoDet checksum mismatch. No model was installed.')
        partial.replace(DEST)
        print('NanoDet installed and verified.')
    finally:
        if partial.exists():partial.unlink()


if __name__=='__main__':download()
