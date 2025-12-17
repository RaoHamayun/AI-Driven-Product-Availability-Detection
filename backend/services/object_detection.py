from ultralytics import YOLO
from backend.config import YOLO_MODEL, CONFIDENCE_THRESHOLD

model = YOLO(YOLO_MODEL)

def detect_objects(image):
    results = model(image)[0]

    if results.boxes is None:
        return results

    mask = results.boxes.conf.cpu().numpy() >= CONFIDENCE_THRESHOLD
    results.boxes = results.boxes[mask]

    return results
