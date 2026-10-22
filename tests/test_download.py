"""Regression coverage for interrupted model downloads, without network access."""
import importlib.util
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

path = Path(__file__).resolve().parents[1] / 'scripts' / 'resume_weights.py'
spec = importlib.util.spec_from_file_location('resume_weights_test', path)
download = importlib.util.module_from_spec(spec)
spec.loader.exec_module(download)


class Response(io.BytesIO):
    status = 206
    def __init__(self, data, start, end, total, interrupt=False):
        super().__init__(data)
        self.headers = {'Content-Range': f'bytes {start}-{end}/{total}'}
        self.interrupt = interrupt
        self.calls = 0

    def read(self, size=-1):
        self.calls += 1
        if self.interrupt:
            if self.calls == 1:
                return super().read(min(300, size))
            raise TimeoutError('simulated connection interruption')
        return super().read(size)


class ModelDownloadTests(unittest.TestCase):
    def test_interrupted_transfer_preserves_bytes_and_resumes(self):
        payload = bytes(range(256)) * 20
        requested = []
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp)
            partial = target / 'model.safetensors.partial'
            partial.write_bytes(payload[:1000])
            def respond(request, timeout):
                begin, end = map(int, request.get_header('Range').split('=')[1].split('-'))
                requested.append(begin)
                return Response(payload[begin:end+1], begin, end, len(payload), interrupt=len(requested)==1)
            with patch.object(download,'TARGET',target), patch.object(download,'PARTIAL',partial), patch.object(download,'TOTAL',len(payload)), patch.object(download.urllib.request,'urlopen',side_effect=respond), patch.object(download.time,'sleep'):
                download.main()
            self.assertEqual(requested, [1000,1300])
            self.assertEqual((target/'model.safetensors').read_bytes(), payload)
            self.assertTrue((target/'download-complete.json').exists())
            self.assertFalse(partial.exists())

    def test_incorrect_range_never_publishes_a_model(self):
        payload = b'0123456789' * 100
        with tempfile.TemporaryDirectory() as temp:
            target=Path(temp)
            partial=target/'model.safetensors.partial'
            partial.write_bytes(payload[:100])
            def wrong(request,timeout):
                return Response(payload, 0, len(payload)-1, len(payload))
            with patch.object(download,'TARGET',target), patch.object(download,'PARTIAL',partial), patch.object(download,'TOTAL',len(payload)), patch.object(download.urllib.request,'urlopen',side_effect=wrong), patch.object(download.time,'sleep'):
                with self.assertRaises(AssertionError):
                    download.main()
            self.assertEqual(partial.read_bytes(), payload[:100])
            self.assertFalse((target/'download-complete.json').exists())


if __name__=='__main__':unittest.main()
