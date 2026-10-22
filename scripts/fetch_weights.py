"""Fetch the pinned official model; completed weight segments survive retries."""
import concurrent.futures
import json
import os
import time
import urllib.request
from pathlib import Path
from resume_weights import main as resume_weights, REVISION, REPO

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'models' / 'smolvlm2-500m'
FILES = ['added_tokens.json','README.md','.gitattributes','chat_template.json',
         'config.json','generation_config.json','preprocessor_config.json','merges.txt',
         'processor_config.json','special_tokens_map.json','tokenizer_config.json',
         'tokenizer.json','vocab.json']


def main():
    TARGET.mkdir(parents=True,exist_ok=True)
    ready=TARGET/'download-complete.json'
    if ready.exists():
        info=json.loads(ready.read_text(encoding='utf-8'))
        if info['revision'] == REVISION and all((TARGET/name).exists() for name in FILES+['model.safetensors']):
            print('Pinned model is already available locally.',flush=True)
            return
    print('Model revision: '+REVISION,flush=True)

    def download(name):
        target=TARGET/name
        if target.exists():return
        partial=TARGET/(name+'.partial')
        for attempt in range(3):
            try:
                url=f'https://huggingface.co/{REPO}/resolve/{REVISION}/{name}'
                with urllib.request.urlopen(url,timeout=60) as response, partial.open('wb') as output:
                    expected=int(response.headers.get('Content-Length',0))
                    size=0
                    while chunk:=response.read(1024*1024):
                        output.write(chunk)
                        size+=len(chunk)
                    if expected and size!=expected:raise RuntimeError('Incomplete file: '+name)
                os.replace(partial,target)
                print('Downloaded: '+name,flush=True)
                return
            except Exception:
                if attempt==2:raise
                time.sleep(2)
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(download,FILES))
    resume_weights()


if __name__=='__main__':main()
