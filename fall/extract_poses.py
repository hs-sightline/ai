"""Run the app's own pose engine over every GMDCSA24 video at features.FPS.

Writes data/poses/<video id>.json with every detected body per sampled frame, so the
classifier and the current rules (app/incidents.py) can be replayed on exactly the same poses.
Meant for Colab (fall/colab/): about 10 minutes on 2 CPU cores.
"""
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from fall.features import FPS  # noqa: E402
from fall.gmdcsa24 import DATA, load_index  # noqa: E402

POSES = Path(__file__).resolve().parent / 'data' / 'poses'


def extract(row):
    from app.pose import pose_engine
    target = POSES / f'{row["id"]}.json'
    if target.is_file():
        return row['id'], 'cached'
    cv2.setNumThreads(1)
    capture = cv2.VideoCapture(str(DATA / row['file']))
    source_fps = capture.get(cv2.CAP_PROP_FPS) or 30
    frames, index, next_t = [], 0, 0.0
    while True:
        ok, bgr = capture.read()
        if not ok:
            break
        t = index / source_fps
        index += 1
        if t + 1e-6 < next_t:
            continue
        next_t += 1 / FPS
        frames.append({'t': round(t, 3), 'poses': pose_engine.extract(bgr)['poses']})
    capture.release()
    target.write_text(json.dumps({'id': row['id'], 'source_fps': source_fps, 'frames': frames}), encoding='utf-8')
    return row['id'], f'{len(frames)} frames'


def main():
    POSES.mkdir(parents=True, exist_ok=True)
    rows = load_index()
    workers = max(1, (os.cpu_count() or 2))
    with ProcessPoolExecutor(workers) as pool:
        for done, (video, status) in enumerate(pool.map(extract, rows), 1):
            print(f'[{done}/{len(rows)}] {video}: {status}', flush=True)


if __name__ == '__main__':
    main()
