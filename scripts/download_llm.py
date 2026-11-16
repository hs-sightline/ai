"""Base model for the function-call sLLM (llm/adapter). Public mirror of meta-llama/Llama-3.2-1B-Instruct (Llama 3.2 Community License)."""
import hashlib,json,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FOLDER=ROOT/'models'/'llama-3.2-1b-instruct'
REPO='unsloth/Llama-3.2-1B-Instruct'
REVISION='5a8abab4a5d6f164389b1079fb721cfab8d7126c'
FILES={'config.json':894,'generation_config.json':239,'model.safetensors':2471645608,'special_tokens_map.json':454,'tokenizer.json':17209920,'tokenizer_config.json':54669}
SHA={'model.safetensors':'1ff795ff6a07e6a68085d206fb84417da2f083f68391c2843cd2b8ac6df8538f','tokenizer.json':'6b9e4e7fb171f92fd137b777cc2714bf87d11576700a1dcd7a399e7bbe39537b'}


def sha256(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        while chunk:=f.read(16*1024*1024):h.update(chunk)
    return h.hexdigest()


def download():
    FOLDER.mkdir(parents=True,exist_ok=True)
    manifest={}
    for name,size in FILES.items():
        path=FOLDER/name
        if not(path.is_file() and path.stat().st_size==size):
            partial=path.with_suffix(path.suffix+'.partial')
            url=f'https://huggingface.co/{REPO}/resolve/{REVISION}/{name}'
            with urllib.request.urlopen(url,timeout=90) as source,partial.open('wb') as out:
                total=0
                while chunk:=source.read(1024*1024):
                    out.write(chunk);total+=len(chunk)
                    if total%(64*1024*1024)==0:print(f'{name}: {total//1024//1024} MB',flush=True)
            if partial.stat().st_size!=size:raise RuntimeError(f'{name}: size mismatch')
            partial.replace(path)
        digest=sha256(path)
        if name in SHA and digest!=SHA[name]:raise RuntimeError(f'{name}: checksum mismatch')
        manifest[name]={'size':size,'sha256':digest}
        print(f'{name}: verified',flush=True)
    (FOLDER/'download-complete.json').write_text(json.dumps({'model':REPO,'revision':REVISION,'files':manifest},indent=2),encoding='utf-8')

if __name__=='__main__':download()
