import hashlib,json,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FOLDER=ROOT/'models'/'whisper-base'
REVISION='ebe41f70d5b6dfa9166e2c581c45c9c0cfc57b66'
FILES={'config.json':2309,'model.bin':145217532,'tokenizer.json':2203239,'vocabulary.txt':459861}
SHA='d01c3014881c9c6f3133c182f3d2887eb6ca1c789a7538c5c007196857a0a6a9'


def download():
    FOLDER.mkdir(parents=True,exist_ok=True)
    manifest={}
    for name,size in FILES.items():
        path=FOLDER/name
        if not(path.is_file() and path.stat().st_size==size):
            partial=path.with_suffix(path.suffix+'.partial')
            url=f'https://huggingface.co/Systran/faster-whisper-base/resolve/{REVISION}/{name}'
            with urllib.request.urlopen(url,timeout=90) as source,partial.open('wb') as out:
                total=0
                while chunk:=source.read(1024*1024):
                    out.write(chunk);total+=len(chunk)
                    if total%(16*1024*1024)==0:print(f'{name}: {total//1024//1024} MB',flush=True)
            if partial.stat().st_size!=size:raise RuntimeError(f'{name}: size mismatch')
            if name=='model.bin' and hashlib.sha256(partial.read_bytes()).hexdigest()!=SHA:raise RuntimeError('Model checksum mismatch')
            partial.replace(path)
        digest=hashlib.sha256(path.read_bytes()).hexdigest()
        if name=='model.bin' and digest!=SHA:raise RuntimeError('Installed model checksum mismatch')
        manifest[name]={'size':size,'sha256':digest}
        print(f'{name}: verified',flush=True)
    (FOLDER/'download-complete.json').write_text(json.dumps({'model':'Systran/faster-whisper-base','revision':REVISION,'files':manifest},indent=2),encoding='utf-8')

if __name__=='__main__':download()
