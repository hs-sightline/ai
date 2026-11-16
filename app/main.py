import json
import logging
import re
import shutil
import sqlite3
import threading
import uuid
from concurrent.futures import ThreadPoolExecutor
from contextlib import asynccontextmanager, contextmanager
from datetime import datetime, timezone
from pathlib import Path

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import FileResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from PIL import Image
from starlette.concurrency import run_in_threadpool

from .media import IMAGE_TYPES, VIDEO_TYPES, MAX_BYTES, sample_media
from .model import ROOT, vision
from .detector import detector
from .live import LiveConfig, live
from .pose import pose_engine
from .speech import speech
from .assistant import answer_query, TOOLS
from .function_call import answer_with_llm, router as llm_router
from .translation import korean
from .mobile import create_mobile_router

DATA = ROOT / "data"
MEDIA = DATA / "media"
DB = DATA / "sightline.db"
DIST = ROOT / "dist"
jobs = {}
jobs_lock = threading.Lock()
executor = None
logger = logging.getLogger("sightline")


def now():
    return datetime.now(timezone.utc).isoformat()


@contextmanager
def connection():
    conn = sqlite3.connect(DB, timeout=15)
    conn.row_factory = sqlite3.Row
    try:
        with conn:
            yield conn
    finally:
        conn.close()


def init_db():
    MEDIA.mkdir(parents=True, exist_ok=True)
    with connection() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS analyses (
            id TEXT PRIMARY KEY, filename TEXT NOT NULL, location TEXT NOT NULL,
            created_at TEXT NOT NULL, status TEXT NOT NULL, note TEXT NOT NULL DEFAULT '',
            payload TEXT NOT NULL, updated_at TEXT NOT NULL)""")


def record(row):
    item = dict(row)
    item["analysis"] = json.loads(item.pop("payload"))
    return item


def get_record(record_id):
    with connection() as conn:
        row = conn.execute("SELECT * FROM analyses WHERE id = ?", (record_id,)).fetchone()
    if not row:
        raise HTTPException(404, "기록을 찾을 수 없습니다.")
    return record(row)


@asynccontextmanager
async def lifespan(app):
    global executor
    executor = ThreadPoolExecutor(max_workers=1, thread_name_prefix="local-vision")
    init_db()
    llm_router.preload()  # 학습한 sLLM을 미리 불러 첫 음성 질문 지연을 줄인다(없으면 규칙 처리)
    yield
    mobile.stop()
    live.stop()
    executor.shutdown(wait=False, cancel_futures=True)


app = FastAPI(title="Sightline · 현장 관제", lifespan=lifespan)
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1", "localhost", "10.0.2.2", "testserver"])


@app.middleware("http")
async def local_only(request, call_next):
    # Block foreign websites from submitting to this unauthenticated loopback app.
    if request.method not in {"GET", "HEAD", "OPTIONS"}:
        origin = request.headers.get("origin")
        if origin and origin != str(request.base_url).rstrip("/"):
            return __import__("fastapi").responses.JSONResponse(
                status_code=403, content={"detail": "이 앱의 화면에서 요청해 주세요."})
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "same-origin"
    return response


def set_job(job_id, **values):
    with jobs_lock:
        jobs[job_id].update(values)


def submit(kind, work):
    with jobs_lock:
        if any(j["status"] in {"queued", "running"} for j in jobs.values()):
            raise HTTPException(409, "진행 중인 작업이 끝난 뒤 다시 시도해 주세요.")
        job_id = uuid.uuid4().hex
        jobs[job_id] = {"id": job_id, "kind": kind, "status": "queued", "stage": "작업 대기", "created_at": now()}
        if len(jobs) > 100:
            jobs.pop(next(iter(jobs)))

    def run():
        set_job(job_id, status="running")
        try:
            result = work(job_id)
            set_job(job_id, status="completed", stage="완료", result=result)
        except Exception as exc:
            logger.exception("Job %s failed", job_id)
            set_job(job_id, status="failed", stage="작업 실패", error=str(exc)[:600])
    executor.submit(run)
    return {"job_id": job_id}


def open_frames(record_id, frames):
    images = []
    for frame in frames:
        with Image.open(MEDIA / record_id / frame["name"]) as image:
            images.append(image.convert("RGB"))
    return images


FOCUSES = {
    "overview": "Describe the visible scene, people, objects, and activities in these images. Be specific and brief.",
    "passage": "Describe the walkway or floor area. What objects are visible and where are they? Is the visible walking path obstructed? If no walkway is visible, say so.",
    "people": "Describe the visible people, their positions and activities. Do not infer identity or intent. If no people are visible, say so.",
}


@app.get("/api/health")
def health():
    return {"ok": True, "app": "sightline", "service": "ai", "model": vision.info(), "translation": korean.info(), "detector": detector.info(), "pose": pose_engine.info(), "speech": speech.info(), "storage": "local", "max_upload_mb": 100, "max_video_seconds": 120}


@app.post("/api/model/load")
def load_model():
    def work(job_id):
        set_job(job_id, stage="모델 준비 중 · 처음에는 다운로드가 필요합니다")
        info = vision.load()
        set_job(job_id, stage="한국어 설명 모델 준비 중")
        korean.load()
        return info
    return submit("model", work)


@app.get("/api/jobs/{job_id}")
def job(job_id: str):
    with jobs_lock:
        if job_id not in jobs:
            raise HTTPException(404, "작업을 찾을 수 없습니다.")
        return dict(jobs[job_id])


@app.post("/api/analyses")
async def analyze(file: UploadFile = File(...), location: str = Form("1층 공용 통로"),
                  focus: str = Form("overview"), frames: int = Form(4)):
    filename = Path((file.filename or "upload").replace("\\", "/")).name[:200]
    ext = Path(filename).suffix.lower()
    if ext not in IMAGE_TYPES | VIDEO_TYPES:
        raise HTTPException(400, "지원하지 않는 파일 형식입니다.")
    if focus not in FOCUSES or frames not in {2, 4, 6}:
        raise HTTPException(400, "분석 설정을 확인해 주세요.")
    location = location.strip()[:80] or "장소 미지정"
    record_id = uuid.uuid4().hex
    folder = MEDIA / record_id
    folder.mkdir(parents=True)
    source = folder / f"original{ext}"
    size = 0
    try:
        with source.open("wb") as dest:
            while chunk := await file.read(1024 * 1024):
                size += len(chunk)
                if size > MAX_BYTES:
                    raise HTTPException(413, "파일은 최대 100MB까지 올릴 수 있습니다.")
                dest.write(chunk)
        if not size:
            raise HTTPException(400, "빈 파일입니다.")

        def work(job_id):
            saved = False
            try:
                set_job(job_id, stage="영상에서 대표 장면 추출 중")
                media = sample_media(source, folder, frames)
                set_job(job_id, stage="모델 준비 중" if vision.model is None else "AI가 대표 장면을 분석하고 있습니다")
                vision.load()
                set_job(job_id, stage=f"AI가 {len(media['frames'])}개 장면을 분석하고 있습니다")
                images = open_frames(record_id, media["frames"])
                question = FOCUSES[focus] + " Only describe what is visible. Do not invent events outside these images."
                result = vision.infer(images, question)
                payload = {**media, **result, "focus": focus, "question": question,
                           "source": source.name, "size": size, "messages": [],
                           "method": "sampled_frames", "frame_count": len(images)}
                stamp = now()
                with connection() as conn:
                    conn.execute("INSERT INTO analyses VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                                 (record_id, filename, location, stamp, "unreviewed", "",
                                  json.dumps(payload, ensure_ascii=False), stamp))
                saved = True
                return get_record(record_id)
            finally:
                if not saved:
                    shutil.rmtree(folder, ignore_errors=True)

        return submit("analysis", work)
    except Exception:
        shutil.rmtree(folder, ignore_errors=True)
        raise
    finally:
        await file.close()


@app.get("/api/analyses")
def list_analyses():
    with connection() as conn:
        rows = conn.execute("SELECT * FROM analyses ORDER BY created_at DESC").fetchall()
    return {"items": [record(row) for row in rows]}


@app.get("/api/analyses/{record_id}")
def read_analysis(record_id: str):
    return get_record(record_id)


class Review(BaseModel):
    status: str
    note: str = Field(default="", max_length=2000)


@app.patch("/api/analyses/{record_id}")
def review(record_id: str, update: Review):
    if update.status not in {"unreviewed", "attention", "resolved"}:
        raise HTTPException(400, "알 수 없는 처리 상태입니다.")
    get_record(record_id)
    with connection() as conn:
        conn.execute("UPDATE analyses SET status=?, note=?, updated_at=? WHERE id=?",
                     (update.status, update.note, now(), record_id))
    return get_record(record_id)


QUICK_QUESTIONS = {
    "summary": "Briefly summarize what is visible in these images.",
    "obstacles": "What objects are on the floor or walkway? Describe their positions. If no walkway is visible, say so.",
    "people": "What are the visible people doing? Describe only visible actions.",
    "changes": "Compare these images in chronological order. What visible differences are there? Do not guess what happened between them.",
}


class Question(BaseModel):
    question: str = Field(min_length=1, max_length=600)
    preset: str | None = None


@app.post("/api/analyses/{record_id}/questions")
def ask(record_id: str, body: Question):
    item = get_record(record_id)
    question = body.question.strip()
    if not question:
        raise HTTPException(400, "질문을 입력해 주세요.")
    if body.preset and body.preset not in QUICK_QUESTIONS:
        raise HTTPException(400, "질문 항목을 확인해 주세요.")
    translated = QUICK_QUESTIONS.get(body.preset, question)
    if not body.preset and re.search("[가-힣]", question):
        raise HTTPException(400, "이 모델은 영어 질문을 권장합니다. 위의 한국어 질문 버튼은 영어로 자동 전달됩니다.")

    def work(job_id):
        set_job(job_id, stage="AI가 장면을 다시 확인하고 있습니다")
        images = open_frames(record_id, item["analysis"]["frames"])
        result = vision.infer(images, translated + " Answer briefly based only on visible evidence.")
        latest = get_record(record_id)["analysis"]
        message = {"question": question, "model_question": translated,
                   "answer": result["text"], "seconds": result["seconds"], "created_at": now()}
        if result.get("text_original"):
            message.update(answer_original=result["text_original"], translation=result["translation"])
        latest["messages"].append(message)
        with connection() as conn:
            conn.execute("UPDATE analyses SET payload=?, updated_at=? WHERE id=?",
                         (json.dumps(latest, ensure_ascii=False), now(), record_id))
        return get_record(record_id)
    return submit("question", work)


@app.get("/api/media/{record_id}/{name}")
def media_file(record_id: str, name: str):
    item = get_record(record_id)
    allowed = {item["analysis"]["source"]} | {f["name"] for f in item["analysis"]["frames"]}
    if name not in allowed:
        raise HTTPException(404, "파일을 찾을 수 없습니다.")
    return FileResponse(MEDIA / record_id / name)


@app.get("/")
def home():
    return FileResponse(DIST / "index.html")


app.mount("/static", StaticFiles(directory=DIST), name="static")


def attach_live_followup(record_id, frame):
    """Append the photo taken a few seconds after a fall candidate, or note that analysis ended first."""
    latest = get_record(record_id)["analysis"]
    if frame is None:
        followup = {"status": "missing", "text": "분석이 먼저 끝나 감지 이후 장면은 없습니다."}
    else:
        seconds = frame["seconds_after"]
        name = f"frame-{len(latest['frames'])}.jpg"
        (MEDIA / record_id / name).write_bytes(frame["raw"])
        latest["frames"].append({"timestamp": frame["source_time"], "name": name, "captured_at": frame["captured_at"],
                                 "label": f"감지 {seconds:g}초 후"})
        latest["frame_count"] = len(latest["frames"])
        latest["size"] = latest.get("size", 0) + len(frame["raw"])
        followup = {"status": "captured", "seconds_after": seconds, "text": f"감지 {seconds:g}초 뒤: {frame['status']}"}
    latest["followup"] = followup
    latest["text"] = f"{latest['text']} {followup['text']}"
    with connection() as conn:
        conn.execute("UPDATE analyses SET payload=?, updated_at=? WHERE id=?",
                     (json.dumps(latest, ensure_ascii=False), now(), record_id))
    return get_record(record_id)


def save_live_snapshot(snapshot, description=None):
    if "followup_for" in snapshot:
        return attach_live_followup(snapshot["followup_for"], snapshot["frame"])
    record_id = uuid.uuid4().hex
    folder = MEDIA / record_id
    folder.mkdir(parents=True)
    config = snapshot["config"]
    rule = snapshot["rule"]
    incident = snapshot.get("incident")
    source_label = "카메라" if config["source"] == "camera" else "영상 재생"
    label = incident["label"] if incident else "구역 감지"
    text = incident["text"] if incident else (
        f"지정 구역에서 {config['min_people']}명 이상의 사람이 {config['dwell_seconds']:g}초 이상 "
        f"연속 감지되었습니다. 기록 시점 구역 내 탐지 인원: {rule['people_in_zone']}명. "
        "탐지 박스의 하단 중심점을 기준으로 합니다. 동일 인물의 체류 시간이나 위험 상황을 판정한 결과는 아닙니다.")
    evidence_frames = snapshot.get("evidence_frames") or [snapshot]
    frames = [{"timestamp": frame["source_time"], "name": f"frame-{index}.jpg", "captured_at": frame["captured_at"],
               **({"label": frame["label"]} if frame.get("label") else {})}
              for index, frame in enumerate(evidence_frames)]
    live_metadata = {key: snapshot[key] for key in ("session_id", "captured_at", "source_time", "config", "rule", "detections")}
    live_metadata.update(poses=snapshot.get("poses", []), incident=incident)
    payload = {"kind": "image", "duration": 0, "frames": frames,
               "text": description["text"] if description else text,
               "seconds": description["seconds"] if description else round(snapshot["inference_ms"] / 1000, 3),
               "model": description["model"] if description else "OpenCV-Zoo/MediaPipe-Pose" if incident else detector.info()["id"],
               "source": "original.jpg", "size": sum(len(f["raw"]) for f in evidence_frames), "messages": [], "frame_count": len(frames),
               "method": "live_description" if description else "live_incident" if incident else "live_rule",
               "event_kind": incident["kind"] if incident else "scene_description" if description else "zone_occupancy",
               "live": live_metadata}
    if description:
        for key in ("text_original", "translation", "vision_seconds"):
            if key in description:
                payload[key] = description[key]
    try:
        (folder / "original.jpg").write_bytes(snapshot["raw"])
        for frame, metadata in zip(evidence_frames, frames):
            (folder / metadata["name"]).write_bytes(frame["raw"])
        stamp = now()
        with connection() as conn:
            conn.execute("INSERT INTO analyses VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                         (record_id, f"{source_label} · {'장면 설명' if description else label}", config["location"],
                          snapshot["captured_at"], "unreviewed", "", json.dumps(payload, ensure_ascii=False), stamp))
        return get_record(record_id)
    except Exception:
        shutil.rmtree(folder, ignore_errors=True)
        raise


@app.post("/api/live/sessions")
def start_live(config: LiveConfig):
    return live.start(config)


@app.delete("/api/live/sessions/{session_id}")
def stop_live(session_id: str):
    return live.stop(session_id)


@app.post("/api/live/sessions/{session_id}/frames")
async def live_frame(session_id: str, file: UploadFile = File(...), seq: int = Form(..., ge=0),
                     source_time: float = Form(..., ge=0, allow_inf_nan=False), event_ack: str = Form(default="", max_length=32)):
    try:
        raw = await file.read(1024 * 1024 + 1)
        return await run_in_threadpool(live.process, session_id, raw, seq, source_time, save_live_snapshot, event_ack)
    finally:
        await file.close()


class LiveDescription(BaseModel):
    event_id: str | None = Field(default=None, pattern=r"^[a-f0-9]{32}$")


@app.post("/api/live/sessions/{session_id}/describe")
def describe_live(session_id: str, body: LiveDescription):
    if body.event_id:
        item = get_record(body.event_id)
        metadata = item["analysis"].get("live", {})
        if metadata.get("session_id") != session_id:
            raise HTTPException(400, "해당 관제의 기록이 아닙니다.")
        snapshot = {**metadata, "raw": (MEDIA / item["id"] / "original.jpg").read_bytes()}
    else:
        snapshot = live.snapshot(session_id)

    def work(job_id):
        import io
        set_job(job_id, stage="선택한 시점의 장면 설명 중 · 실시간 탐지는 계속됩니다")
        if body.event_id:
            images = open_frames(item["id"], item["analysis"]["frames"])
        else:
            with Image.open(io.BytesIO(snapshot["raw"])) as image:
                images = [image.convert("RGB")]
        result = vision.infer(images,
                              "Describe the visible people's posture and changes across these images in chronological order, in two short sentences. "
                              "Only describe visible evidence. Do not infer injury, danger, identity or intent.", max_new_tokens=80)
        if body.event_id:
            latest = get_record(body.event_id)["analysis"]
            latest["description"] = {**result, "captured_at": snapshot["captured_at"], "created_at": now()}
            with connection() as conn:
                conn.execute("UPDATE analyses SET payload=?, updated_at=? WHERE id=?",
                             (json.dumps(latest, ensure_ascii=False), now(), body.event_id))
            return get_record(body.event_id)
        return save_live_snapshot(snapshot, result)

    result = submit("live_description", work)
    return {**result, "captured_at": snapshot["captured_at"]}


class AssistantQuery(BaseModel):
    question: str = Field(default="", max_length=600)
    intent: str | None = Field(default=None, max_length=30)
    location: str = Field(default="", max_length=80)
    session_id: str | None = Field(default=None, pattern=r"^[a-f0-9]{32}$")
    selected_id: str | None = Field(default=None, max_length=64)


@app.post("/api/assistant/query")
def query_assistant(body: AssistantQuery):
    if not body.question.strip() and not body.intent:
        raise HTTPException(400, "질문을 입력하거나 말씀해 주세요.")
    if body.intent and body.intent not in TOOLS[0]["parameters"]["properties"]["intent"]["enum"]:
        raise HTTPException(400, "지원하지 않는 조회 항목입니다.")
    snapshot = None
    with live.lock:
        session_id = body.session_id or (live.session["id"] if live.session else None)
        if session_id:
            try:
                snapshot = live.snapshot(session_id)
            except HTTPException:
                pass
    items = list_analyses()["items"]
    if not body.intent:
        result = answer_with_llm(body.question.strip(), items, snapshot, body.selected_id)
        if result:
            return result
    return {**answer_query(body.question.strip(), items, snapshot, body.intent, body.location), "engine": "rules"}


@app.get("/api/assistant/llm")
def assistant_llm():
    return llm_router.info()


@app.get("/api/assistant/tools")
def assistant_tools():
    return {"provider": "Sightline", "suda_connected": False,
            "note": "SUDA SDK 연동을 위한 앱 조회 인터페이스입니다. SUDA 자체 SDK 규격을 구현하거나 연결한 상태는 아닙니다.",
            "endpoint": "/api/assistant/query", "tools": TOOLS}


@app.get("/api/speech/status")
def speech_status():
    return speech.info()


@app.post("/api/speech/transcribe")
async def transcribe_speech(file: UploadFile = File(...)):
    try:
        raw = await file.read(4 * 1024 * 1024 + 1)
        return await run_in_threadpool(speech.transcribe, raw)
    finally:
        await file.close()


class SpeechText(BaseModel):
    text: str = Field(min_length=1, max_length=800)


@app.post("/api/speech/synthesize")
async def synthesize_speech(body: SpeechText):
    wav = await run_in_threadpool(speech.synthesize, body.text)
    return Response(wav, media_type="audio/wav", headers={"Cache-Control": "no-store"})

@app.get("/api/samples/{sample_id}")
def sample_video(sample_id: str):
    names={"fall":"staged-fall.mp4", "normal":"lying-on-bed.mp4"}
    if sample_id not in names:
        raise HTTPException(404, "예제 영상을 찾을 수 없습니다.")
    path=ROOT / "samples" / names[sample_id]
    if not path.is_file():
        raise HTTPException(404, "예제 영상이 설치되어 있지 않습니다. PC 카메라나 직접 선택한 영상을 사용해 주세요.")
    return FileResponse(path, media_type="video/mp4")


mobile_router, mobile = create_mobile_router(save_live_snapshot)
app.include_router(mobile_router)
