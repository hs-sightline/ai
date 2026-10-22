import io
import json
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

import cv2
import numpy as np
from PIL import Image
from fastapi.testclient import TestClient
import app.main as server
from app.media import sample_media


class PrototypeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.root = Path(cls.temp.name)
        cls.patches = [patch.object(server, 'DATA', cls.root),
                       patch.object(server, 'MEDIA', cls.root / 'media'),
                       patch.object(server, 'DB', cls.root / 'test.db')]
        for p in cls.patches:
            p.start()
        cls.client_context = TestClient(server.app)
        cls.client = cls.client_context.__enter__()

    @classmethod
    def tearDownClass(cls):
        cls.client_context.__exit__(None, None, None)
        for p in cls.patches:
            p.stop()
        cls.temp.cleanup()

    def image_bytes(self):
        buf = io.BytesIO()
        Image.new('RGB', (320, 180), 'blue').save(buf, format='PNG')
        return buf.getvalue()

    def await_job(self, job_id):
        for _ in range(100):
            job = self.client.get('/api/jobs/' + job_id).json()
            if job['status'] in {'completed', 'failed'}:
                return job
            time.sleep(.03)
        self.fail('Job did not complete')

    def test_home_health_and_assets(self):
        self.assertEqual(self.client.get('/').status_code, 200)
        self.assertEqual(self.client.get('/static/app.js').status_code, 200)
        self.assertEqual(self.client.get('/api/health').json()['app'], 'sightline')

    def test_invalid_uploads_are_rejected(self):
        self.assertEqual(self.client.post('/api/analyses', files={'file':('x.exe', b'bad')}).status_code, 400)
        self.assertEqual(self.client.post('/api/analyses', files={'file':('empty.png', b'')}).status_code, 400)
        self.assertEqual(self.client.post('/api/analyses', files={'file':('ok.png', self.image_bytes())}, data={'frames':'50'}).status_code, 400)

    def test_broken_media_fails_without_persisting(self):
        before = len(self.client.get('/api/analyses').json()['items'])
        result = self.client.post('/api/analyses', files={'file':('broken.png', b'not an image')})
        job = self.await_job(result.json()['job_id'])
        self.assertEqual(job['status'], 'failed')
        self.assertEqual(len(self.client.get('/api/analyses').json()['items']), before)

    def test_foreign_origin_rejected(self):
        r = self.client.post('/api/model/load', headers={'Origin':'https://unrelated.example'})
        self.assertEqual(r.status_code, 403)

    def test_upload_review_question_roundtrip(self):
        # Unit test fixture only. Production model module is not changed.
        fixture = {'text':'TEST FIXTURE: blue image', 'seconds':0.1, 'model':'test-fixture'}
        with patch.object(server.vision, 'load', return_value={}), patch.object(server.vision, 'infer', return_value=fixture):
            response = self.client.post('/api/analyses', files={'file':('../../sample.png',self.image_bytes(),'image/png')}, data={'location':'A동','focus':'overview','frames':'2'})
            self.assertEqual(response.status_code, 200)
            job = self.await_job(response.json()['job_id'])
            self.assertEqual(job['status'], 'completed', job)
            item = job['result']
            record_id = item['id']
            self.assertEqual(item['filename'], 'sample.png')
            self.assertEqual(item['status'], 'unreviewed')
            self.assertEqual(item['analysis']['frame_count'], 1)
            frame = item['analysis']['frames'][0]['name']
            self.assertEqual(self.client.get(f'/api/media/{record_id}/{frame}').status_code, 200)
            self.assertEqual(self.client.get(f'/api/media/{record_id}/sightline.db').status_code, 404)
            self.assertEqual(self.client.patch(f'/api/analyses/{record_id}', json={'status':'attention','note':'실제 장면 확인'}).status_code, 200)
            reloaded = self.client.get(f'/api/analyses/{record_id}').json()
            self.assertEqual(reloaded['note'], '실제 장면 확인')
            self.assertEqual(reloaded['status'], 'attention')
            self.assertEqual(self.client.patch(f'/api/analyses/{record_id}', json={'status':'unknown'}).status_code, 400)
            self.assertEqual(self.client.post(f'/api/analyses/{record_id}/questions', json={'question':'  '}).status_code, 400)
            self.assertEqual(self.client.post(f'/api/analyses/{record_id}/questions', json={'question':'어떤 상황?'}).status_code, 400)
            question = self.client.post(f'/api/analyses/{record_id}/questions', json={'question':'무슨 상황이야?','preset':'summary'})
            qa = self.await_job(question.json()['job_id'])
            self.assertEqual(qa['status'], 'completed')
            self.assertEqual(len(qa['result']['analysis']['messages']), 1)
            self.assertEqual(qa['result']['status'], 'attention')

    def test_video_sampling_timestamps_and_pixels(self):
        source = self.root / 'sampling.avi'
        writer = cv2.VideoWriter(str(source), cv2.VideoWriter_fourcc(*'MJPG'), 10, (160, 100))
        self.assertTrue(writer.isOpened())
        for index in range(30):
            writer.write(np.full((100, 160, 3), index * 8, dtype=np.uint8))
        writer.release()
        result = sample_media(source, self.root / 'samples', 4)
        self.assertEqual(result['kind'], 'video')
        self.assertEqual(result['duration'], 3.0)
        self.assertEqual([f['timestamp'] for f in result['frames']], [0.0,1.0,1.9,2.9])
        values=[]
        for f in result['frames']:
            with Image.open(self.root / 'samples' / f['name']) as image:
                values.append(np.array(image).mean())
        self.assertTrue(all(a < b for a,b in zip(values,values[1:])))

    def test_upload_size_limit_cleanup(self):
        before = set(server.MEDIA.iterdir())
        with patch.object(server, 'MAX_BYTES', 10):
            r = self.client.post('/api/analyses', files={'file':('large.png', self.image_bytes())})
        self.assertEqual(r.status_code, 413)
        self.assertEqual(set(server.MEDIA.iterdir()), before)


if __name__ == '__main__':
    unittest.main()
