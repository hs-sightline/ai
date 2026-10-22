"""Resume official model weights in verified HTTP ranges; keep downloaded bytes."""
import concurrent.futures
import json
import os
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'models' / 'smolvlm2-500m'
REVISION = '7b375e1b73b11138ff12fe22c8f2822d8fe03467'
REPO = 'HuggingFaceTB/SmolVLM2-500M-Video-Instruct'
URL = f'https://huggingface.co/{REPO}/resolve/{REVISION}/model.safetensors'
TOTAL = 2029990624
PARTIAL = TARGET / 'model.safetensors.partial'


def main():
    TARGET.mkdir(parents=True, exist_ok=True)
    if (TARGET / 'model.safetensors').exists() and (TARGET / 'model.safetensors').stat().st_size == TOTAL:
        files = [p.name for p in TARGET.iterdir() if p.is_file() and not p.name.startswith(('weight-part-', 'resume-manifest', 'download-complete'))]
        (TARGET/'download-complete.json').write_text(json.dumps({'model':REPO,'revision':REVISION,'files':files},indent=2),encoding='utf-8')
        print('Model weights are already available.', flush=True)
        return
    manifest = TARGET / 'resume-manifest.json'
    if manifest.exists():
        info = json.loads(manifest.read_text())
        start = info['start']
        assert info['revision'] == REVISION and info['total'] == TOTAL
    else:
        start = PARTIAL.stat().st_size if PARTIAL.exists() else 0
        info = {'revision':REVISION, 'start':start, 'total':TOTAL}
        manifest.write_text(json.dumps(info), encoding='utf-8')
    step = 64 * 1024 * 1024
    ranges = [(i, a, min(a+step,TOTAL)-1) for i,a in enumerate(range(start,TOTAL,step))]
    print(f'Resuming from {start//1048576} MB / {TOTAL//1048576} MB with 8 connections', flush=True)

    def fetch(entry):
        i, begin, end = entry
        part = TARGET / f'weight-part-{i:03d}'
        expected = end - begin + 1
        if part.exists() and part.stat().st_size == expected:
            return part
        temp = TARGET / f'weight-part-{i:03d}.partial'
        if temp.exists() and temp.stat().st_size > expected:
            temp.unlink()
        failures = 0
        while (temp.stat().st_size if temp.exists() else 0) < expected:
            offset = temp.stat().st_size if temp.exists() else 0
            range_start = begin + offset
            range_end = min(end, range_start + 16 * 1024 * 1024 - 1)
            try:
                request = urllib.request.Request(URL + f'?download=true&segment={i}&offset={offset}&end={range_end}', headers={'Range':f'bytes={range_start}-{range_end}'})
                with urllib.request.urlopen(request, timeout=45) as response:
                    assert response.status == 206, 'Server did not honor byte range'
                    actual_range = response.headers.get('Content-Range')
                    assert actual_range == f'bytes {range_start}-{range_end}/{TOTAL}', f'Unexpected range: {actual_range}'
                    size = 0
                    with temp.open('ab' if offset else 'wb') as out:
                        while chunk := response.read(256*1024):
                            size += len(chunk)
                            assert size <= range_end-range_start+1, 'Oversized response'
                            out.write(chunk)
                    assert size == range_end-range_start+1, 'Incomplete response'
                failures = 0
            except Exception as exc:
                advanced = (temp.stat().st_size if temp.exists() else 0) > offset
                failures = 0 if advanced else failures + 1
                print(f'Segment {i+1}: retry ({type(exc).__name__}: {exc})', flush=True)
                if failures >= 4:
                    raise
                time.sleep(2)
        assert temp.stat().st_size == expected
        os.replace(temp, part)
        print(f'Segment {i+1}/{len(ranges)} complete', flush=True)
        return part
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        parts=list(pool.map(fetch,ranges))
    with PARTIAL.open('r+b' if PARTIAL.exists() else 'wb') as out:
        out.truncate(start)
        out.seek(start)
        for part in parts:
            with part.open('rb') as inp:
                while chunk := inp.read(1024*1024):out.write(chunk)
    assert PARTIAL.stat().st_size == TOTAL
    os.replace(PARTIAL,TARGET/'model.safetensors')
    files=[p.name for p in TARGET.iterdir() if p.is_file() and not p.name.startswith(('weight-part-','resume-manifest','download-complete'))]
    (TARGET/'download-complete.json').write_text(json.dumps({'model':REPO,'revision':REVISION,'files':files},indent=2),encoding='utf-8')
    for part in parts:part.unlink()
    manifest.unlink()
    print('Model download complete.',flush=True)


if __name__ == '__main__':main()
