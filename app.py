from pathlib import Path
from typing import Annotated

from fastapi import FastAPI, File, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from PIL import Image
import io

from classifier import classify_image

BASE = Path(__file__).parent
app = FastAPI(title="분리배출 도우미")
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")

@app.get("/", response_class=HTMLResponse)
def home():
    return (BASE / "static" / "index.html").read_text(encoding="utf-8")

@app.post("/api/classify")
async def classify(file: Annotated[UploadFile, File(...)]):
    if not file.content_type or not file.content_type.startswith("image/"):
        return {"error": "이미지 파일만 업로드할 수 있습니다."}
    data = await file.read()
    if len(data) > 10 * 1024 * 1024:
        return {"error": "이미지는 10MB 이하로 업로드해 주세요."}
    try:
        image = Image.open(io.BytesIO(data)).convert("RGB")
    except Exception:
        return {"error": "이미지를 읽을 수 없습니다. JPG, PNG 등을 사용해 주세요."}
    return classify_image(image)
