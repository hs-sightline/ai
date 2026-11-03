"""Colab 학습용 노트북과 업로드 zip을 만든다 (GPU 없는 PC용).

python help_request/make_colab_bundle.py   (llm 폴더에서)
→ help_request/colab/Sightline_구조요청_LoRA_Colab.ipynb, help_request/colab/sightline_help_colab.zip
"""
import glob
import json
import os
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LLM = ROOT.parent
OUT = ROOT / 'colab'
OUT.mkdir(exist_ok=True)

cells = [
    ('markdown', '# Sightline 구조 요청 기능 호출 LoRA 학습 (Colab GPU)\n\n'
                 '마음AI에 넘기기 전에 데이터가 학습 가능한지 확인하는 용도입니다. 보드에는 마음AI SUDA 모델을 씁니다.\n\n'
                 '1. 메뉴 **런타임 → 런타임 유형 변경 → T4 GPU** 선택\n'
                 '2. 위에서부터 셀을 차례로 실행 (두 번째 셀에서 `sightline_help_colab.zip` 업로드)\n'
                 '3. 마지막 셀이 `sightline_help_result.zip`(엑셀 + LoRA 가중치 + 채점 결과)을 내려받음\n\n'
                 'T4 기준 학습 약 5~10분, 채점 약 3분.'),
    ('code', '!nvidia-smi --query-gpu=name,memory.total --format=csv'),
    ('code', "from google.colab import files\nimport zipfile, os\nup = files.upload()  # sightline_help_colab.zip 선택\n"
             "zipfile.ZipFile(next(iter(up))).extractall('/content')\nos.listdir('/content/llm/help_request')"),
    ('code', "!pip -q install peft accelerate openpyxl\n!pip -q uninstall -y torchao  # Colab 기본 torchao(구버전)가 peft와 충돌\n"
             "from huggingface_hub import snapshot_download\n"
             "# 공식 meta-llama 저장소는 승인이 필요해 같은 가중치의 공개 미러를 받는다 (Llama 3.2 Community License)\n"
             "snapshot_download('unsloth/Llama-3.2-1B-Instruct', local_dir='/content/models/llama-3.2-1b-instruct', allow_patterns=['*.json', '*.safetensors'])"),
    ('code', "%cd /content/llm\n%env SIGHTLINE_TASK=help_request\n!python train_lora.py --epochs 2 --batch 8 --out adapter  # 결과: help_request/adapter"),
    ('code', "# 학습 전(기본 모델) / 학습 후 채점 → help_request/results/base, help_request/results/adapter\n"
             "!python evaluate.py --base --batch 32 --sets eval boundary\n!python evaluate.py --adapter adapter --batch 32 --sets eval boundary"),
    ('code', "!python help_request/export_xlsx.py\nimport json\nfor n in ['base', 'adapter']:\n"
             "    s = json.load(open(f'help_request/results/{n}/summary.json', encoding='utf-8'))\n"
             "    for k, v in s['sets'].items():\n        print(n, k, '정확 일치', v['exact_match'], '기능', v['function_acc'], '인자', v['arg_acc'])"),
    ('code', "%cd /content/llm/help_request\n!zip -qr /content/sightline_help_result.zip Sightline_구조요청_데이터셋.xlsx adapter results\n"
             "files.download('/content/sightline_help_result.zip')"),
]
nb = {'cells': [{'cell_type': t, 'metadata': {}, 'source': src.splitlines(True), **({'outputs': [], 'execution_count': None} if t == 'code' else {})}
                for t, src in cells],
      'metadata': {'accelerator': 'GPU', 'colab': {'provenance': [], 'gpuType': 'T4'},
                   'kernelspec': {'name': 'python3', 'display_name': 'Python 3'}, 'language_info': {'name': 'python'}},
      'nbformat': 4, 'nbformat_minor': 0}
(OUT / 'Sightline_구조요청_LoRA_Colab.ipynb').write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding='utf-8')

zip_path = OUT / 'sightline_help_colab.zip'
with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as z:
    for f in ['prompting.py', 'train_lora.py', 'evaluate.py', 'spec.py']:
        z.write(LLM / f, f'llm/{f}')
    for f in glob.glob(str(ROOT / '*.py')) + glob.glob(str(ROOT / 'dataset' / '*')):
        z.write(f, 'llm/help_request/' + Path(f).relative_to(ROOT).as_posix())
print(os.path.getsize(zip_path) // 1024, 'KB', len(zipfile.ZipFile(zip_path).namelist()), 'files')
