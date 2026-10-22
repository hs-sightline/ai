import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from fetch_weights import main as fetch_weights
fetch_weights()
from app.model import vision
print('Downloading/loading SmolVLM2-500M on CPU...', flush=True)
print(vision.load(), flush=True)
