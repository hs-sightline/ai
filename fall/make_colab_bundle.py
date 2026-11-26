"""Pack the files the Colab notebook needs into fall/colab/sightline_fall_colab.zip.

The repo is private, so Colab gets this zip instead of a git clone. It holds the app's
pose engine and rules (so training sees the same poses as the live app) and fall/*.py.
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'fall' / 'colab' / 'sightline_fall_colab.zip'
FILES = [
    'app/__init__.py', 'app/pose.py', 'app/incidents.py',
    'app/vendor/__init__.py', 'app/vendor/mp_pose.py', 'app/vendor/mp_persondet.py', 'app/vendor/POSE-LICENSE',
    'scripts/download_incidents.py',
    'fall/__init__.py', 'fall/gmdcsa24.py', 'fall/features.py', 'fall/extract_poses.py', 'fall/train.py', 'fall/infer.py',
]

if __name__ == '__main__':
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as bundle:
        for name in FILES:
            bundle.write(ROOT / name, f'sightline/{name}')
    print(OUT, f'{OUT.stat().st_size / 1024:.0f} KB')
