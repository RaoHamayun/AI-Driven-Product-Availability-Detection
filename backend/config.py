import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "data", "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

YOLO_MODEL = "yolov8n.pt"
CONFIDENCE_THRESHOLD = 0.3
