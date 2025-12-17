from fastapi import FastAPI, UploadFile, File
from fastapi.responses import StreamingResponse, FileResponse
import cv2
import numpy as np
import os
import uuid

from backend.config import UPLOAD_FOLDER
from backend.services.object_detection import detect_objects, model
from backend.services.image_processing import annotate_image, image_to_bytes
from backend.services.video_processing import process_video

app = FastAPI(title="AI-Driven Visual Analysis Tool")

@app.post("/analyze-image/")
async def analyze_image(file: UploadFile = File(...)):
    image_bytes = await file.read()
    img_array = np.frombuffer(image_bytes, np.uint8)
    image = cv2.imdecode(img_array, cv2.IMREAD_COLOR)

    results = detect_objects(image)
    annotated = annotate_image(image, results)

    return StreamingResponse(
        image_to_bytes(annotated),
        media_type="image/jpeg"
    )

@app.post("/analyze-video/")
async def analyze_video(file: UploadFile = File(...)):
    video_id = str(uuid.uuid4())
    input_path = os.path.join(UPLOAD_FOLDER, f"{video_id}.mp4")
    output_path = os.path.join(UPLOAD_FOLDER, f"{video_id}_annotated.mp4")

    with open(input_path, "wb") as f:
        f.write(await file.read())

    summary = process_video(input_path, output_path)

    return {
        "summary": summary,
        "video_url": f"/get-video/{os.path.basename(output_path)}"
    }

@app.get("/get-video/{filename}")
def get_video(filename: str):
    path = os.path.join(UPLOAD_FOLDER, filename)
    return FileResponse(path, media_type="video/mp4")
