"""End-to-end smoke test against a running server using real pretrained weights."""
import json
import time
from pathlib import Path
import httpx

ROOT = Path(__file__).resolve().parents[1]
BASE = 'http://127.0.0.1:8765'
client = httpx.Client(base_url=BASE, timeout=60, trust_env=False)


def wait(job_id):
    stage = None
    started = time.monotonic()
    while time.monotonic() - started < 1200:
        response = client.get('/api/jobs/' + job_id)
        response.raise_for_status()
        job = response.json()
        if stage != job['stage']:
            stage = job['stage']
            print(stage, flush=True)
        if job['status'] == 'failed':
            raise RuntimeError(job.get('error', 'inference failed'))
        if job['status'] == 'completed':
            return job['result']
        time.sleep(2)
    raise RuntimeError('Inference exceeded the smoke-test timeout')


def analyze(name, location):
    with (ROOT / 'samples' / name).open('rb') as source:
        r = client.post('/api/analyses', files={'file':(name, source)},
                        data={'location':location, 'frames':'4', 'focus':'overview'})
    r.raise_for_status()
    result = wait(r.json()['job_id'])
    print(json.dumps({'id':result['id'], 'file':name, 'text':result['analysis']['text'],
                      'seconds':result['analysis']['seconds'], 'frames':result['analysis']['frame_count']}, ensure_ascii=False), flush=True)
    return result


if __name__ == '__main__':
    ready = ROOT / 'models' / 'smolvlm2-500m' / 'download-complete.json'
    deadline = time.monotonic() + 1800
    if not ready.exists():
        print('Waiting for local model download to finish...', flush=True)
    while not ready.exists():
        if time.monotonic() > deadline:
            raise RuntimeError('Model download has not finished yet.')
        time.sleep(2)
    photo = analyze('street.jpg', '공개 예제 · 거리 사진')
    response = client.post(f"/api/analyses/{photo['id']}/questions",
                           json={'question':'사람들은 무엇을 하고 있어?','preset':'people'})
    response.raise_for_status()
    photo = wait(response.json()['job_id'])
    print(json.dumps(photo['analysis']['messages'][-1], ensure_ascii=False), flush=True)
    video = analyze('activity.mp4', '공개 예제 · 10초 행동 영상')
    for record, source_url in [
        (photo, 'https://github.com/ultralytics/assets/releases/download/v0.0.0/bus.jpg'),
        (video, 'https://huggingface.co/datasets/nielsr/video-demo/resolve/main/eating_spaghetti.mp4'),
    ]:
        r = client.patch('/api/analyses/' + record['id'],
                         json={'status':'unreviewed', 'note':'실제 모델 실행 확인에 사용한 공개 예제입니다. 실제 시설의 관제 사건이 아닙니다. 원본: ' + source_url})
        r.raise_for_status()
    (ROOT / 'data' / 'smoke-results.json').write_text(json.dumps({'photo':photo,'video':video}, ensure_ascii=False, indent=2), encoding='utf-8')
    print('REAL_MODEL_SMOKE_TEST_PASSED', flush=True)
