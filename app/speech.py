"""Local Korean speech. Audio stays in memory; no remote recognizer is used."""
import io
import subprocess
import tempfile
import threading
import time
from pathlib import Path
import numpy as np
from fastapi import HTTPException

ROOT=Path(__file__).resolve().parents[1]
MODEL=ROOT/'models'/'whisper-base'


def decode_audio(raw):
    import av
    if not raw or len(raw)>4*1024*1024:raise HTTPException(413,'음성 파일은 4MB 이하여야 합니다.')
    samples=[];count=0
    try:
        with av.open(io.BytesIO(raw)) as container:
            if not container.streams.audio:raise ValueError('No audio stream')
            resampler=av.AudioResampler(format='fltp',layout='mono',rate=16000)
            for frame in container.decode(audio=0):
                for converted in resampler.resample(frame):
                    array=converted.to_ndarray().reshape(-1);count+=len(array)
                    if count>20*16000:raise HTTPException(413,'한 번에 20초 이내로 말씀해 주세요.')
                    samples.append(array)
            for converted in resampler.resample(None):
                array=converted.to_ndarray().reshape(-1);count+=len(array)
                if count>20*16000:raise HTTPException(413,'한 번에 20초 이내로 말씀해 주세요.')
                samples.append(array)
    except HTTPException:raise
    except Exception as exc:raise HTTPException(400,'음성 파일을 읽을 수 없습니다.') from exc
    if count<8000:raise HTTPException(422,'말씀하신 음성이 너무 짧습니다. 다시 녹음해 주세요.')
    audio=np.concatenate(samples).astype(np.float32)
    if not np.isfinite(audio).all() or float(np.sqrt(np.mean(audio**2)))<.002:
        raise HTTPException(422,'음성이 들리지 않았습니다. 마이크를 확인하고 다시 말씀해 주세요.')
    return audio


class LocalSpeech:
    def __init__(self):
        self.model=None;self.lock=threading.Lock();self.tts_lock=threading.Lock();self.status='not_loaded';self.error=None

    def info(self):
        return {'engine':'local','stt':'Whisper base · CPU int8','tts':'Windows 한국어 음성 · Heami','status':self.status,
                'installed':(MODEL/'download-complete.json').exists(),'error':self.error,'suda_connected':False,'max_seconds':20}

    def load(self):
        if self.model is None:
            if not self.info()['installed']:raise HTTPException(503,'음성 모델을 준비 중입니다. 설치 후 다시 시도해 주세요.')
            self.status='loading'
            from faster_whisper import WhisperModel
            try:
                self.model=WhisperModel(str(MODEL),device='cpu',compute_type='int8',cpu_threads=2,num_workers=1,local_files_only=True)
                self.status='ready';self.error=None
            except Exception as exc:
                self.status='error';self.error=str(exc)[:160];raise

    def transcribe(self,raw):
        if not self.lock.acquire(blocking=False):raise HTTPException(409,'이전 음성을 처리 중입니다. 잠시 후 다시 말씀해 주세요.')
        started=time.monotonic()
        try:
            audio=decode_audio(raw);self.load()
            segments,_=self.model.transcribe(audio,language='ko',task='transcribe',beam_size=3,temperature=0,
                condition_on_previous_text=False,vad_filter=True,
                vad_parameters={'min_silence_duration_ms':400},no_speech_threshold=.6)
            text=' '.join(segment.text.strip() for segment in segments).strip()
            if not text:raise HTTPException(422,'말씀을 인식하지 못했습니다. 마이크 가까이에서 다시 말씀해 주세요.')
            return {'text':text,'audio_seconds':round(len(audio)/16000,1),'seconds':round(time.monotonic()-started,2),
                    'engine':'Whisper base','language':'ko','local':True}
        finally:self.lock.release()

    def synthesize(self,text):
        if not text.strip() or len(text)>800:raise HTTPException(400,'읽을 문장은 1~800자여야 합니다.')
        if not self.tts_lock.acquire(blocking=False):raise HTTPException(409,'이전 음성을 만드는 중입니다.')
        try:
            with tempfile.TemporaryDirectory(prefix='sightline-voice-') as folder:
                folder=Path(folder);input_path=folder/'text.txt';output_path=folder/'speech.wav'
                input_path.write_text(text,encoding='utf-8')
                result=subprocess.run(['powershell.exe','-NoProfile','-NonInteractive','-ExecutionPolicy','Bypass','-File',str(ROOT/'scripts'/'speak_local.ps1'),
                    '-InputPath',str(input_path),'-OutputPath',str(output_path)],capture_output=True,timeout=35,
                    creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
                if result.returncode or not output_path.is_file():raise HTTPException(503,'Windows 한국어 음성을 만들 수 없습니다. 답변은 화면에서 확인해 주세요.')
                return output_path.read_bytes()
        except subprocess.TimeoutExpired as exc:raise HTTPException(504,'음성 출력 준비가 지연되고 있습니다. 다시 눌러 주세요.') from exc
        finally:self.tts_lock.release()


speech=LocalSpeech()
