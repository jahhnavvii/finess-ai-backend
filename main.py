from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os
import uuid

from brain import run_chat_ai, analyze_uploaded_file

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/chat")
def chat(payload: dict):
    return run_chat_ai(payload["query"])

@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    temp_filename = f"upload_{uuid.uuid4()}_{file.filename}"
    temp_path = os.path.join("temp", temp_filename)

    os.makedirs("temp", exist_ok=True)

    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        result = analyze_uploaded_file(temp_path)
        return {
            "status": "ok",
            "result": result
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)

@app.get("/")
def health():
    return {"status": "Fi-Ness AI backend running"}
