"""Run integration checks against isolated local storage on port 8766."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
import uvicorn
import app.main as server
server.DATA=ROOT/'data'/'live-validation'
server.MEDIA=server.DATA/'media'
server.DB=server.DATA/'validation.db'
uvicorn.run(server.app,host='127.0.0.1',port=8766,log_level='warning')
