import json, zipfile, glob, os
from pathlib import Path
cells=[
("markdown","# Sightline 기능 호출 sLLM LoRA 학습 (Colab GPU)\n\n1. 메뉴 **런타임 → 런타임 유형 변경 → T4 GPU** 선택\n2. 위에서부터 셀을 차례로 실행 (두 번째 셀에서 `sightline_llm_colab.zip` 업로드)\n3. 마지막 셀이 `sightline_llm_result.zip`(엑셀 + LoRA 가중치 + 채점 결과)을 내려받음\n\nT4 기준 학습 약 10~20분, 채점 약 5분."),
("code","!nvidia-smi --query-gpu=name,memory.total --format=csv"),
("code","from google.colab import files\nimport zipfile, os\nup = files.upload()  # sightline_llm_colab.zip 선택\nzipfile.ZipFile(next(iter(up))).extractall('/content')\nos.listdir('/content/llm')"),
("code","!pip -q install peft accelerate openpyxl\n!pip -q uninstall -y torchao  # Colab 기본 torchao(구버전)가 peft와 충돌\nfrom huggingface_hub import snapshot_download\n# 공식 meta-llama 저장소는 승인이 필요해 같은 가중치의 공개 미러를 받는다 (Llama 3.2 Community License)\nsnapshot_download('unsloth/Llama-3.2-1B-Instruct', local_dir='/content/models/llama-3.2-1b-instruct', allow_patterns=['*.json', '*.safetensors'])"),
("code","%cd /content/llm\n!python train_lora.py --epochs 2 --batch 8 --out adapter  # T4(15GB)는 16이면 메모리 부족"),
("code","# 학습 전(기본 모델) / 학습 후 채점 → results/base, results/adapter\n!python evaluate.py --base --batch 32\n!python evaluate.py --adapter adapter --batch 32"),
("code","# 결과 시트(학습 결과, 오답 분석)를 엑셀에 반영\n!python export_xlsx.py\nimport json\nfor n in ['base', 'adapter']:\n    s = json.load(open(f'results/{n}/summary.json', encoding='utf-8'))\n    for k, v in s['sets'].items():\n        print(n, k, '정확 일치', v['exact_match'], '기능', v['function_acc'], '인자', v['arg_acc'])"),
("code","!zip -qr /content/sightline_llm_result.zip Sightline_기능호출_데이터셋.xlsx adapter results\nfiles.download('/content/sightline_llm_result.zip')"),
]
nb={"cells":[{"cell_type":t,"metadata":{},"source":src.splitlines(True),**({"outputs":[],"execution_count":None} if t=="code" else {})} for t,src in cells],
 "metadata":{"accelerator":"GPU","colab":{"provenance":[],"gpuType":"T4"},"kernelspec":{"name":"python3","display_name":"Python 3"},"language_info":{"name":"python"}},
 "nbformat":4,"nbformat_minor":0}
json.dump(nb,open('colab/Sightline_LoRA_Colab.ipynb','w',encoding='utf-8'),ensure_ascii=False,indent=1)
z=zipfile.ZipFile('colab/sightline_llm_colab.zip','w',zipfile.ZIP_DEFLATED)
for f in glob.glob('*.py')+glob.glob('dataset/*.jsonl')+glob.glob('raw/*.jsonl')+['README.md']:
    z.write(f,'llm/'+Path(f).as_posix())
z.close()
print(os.path.getsize('colab/sightline_llm_colab.zip')//1024,'KB', len(zipfile.ZipFile('colab/sightline_llm_colab.zip').namelist()),'files')
