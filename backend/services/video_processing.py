import cv2
import os
import numpy as np
from backend.services.object_detection import detect_objects, model
from backend.services.image_processing import annotate_image

def process_video(input_path, output_path):
    cap = cv2.VideoCapture(input_path)

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

    summary = {}

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        results = detect_objects(frame)

        if results.boxes is not None:
            for cls_id in results.boxes.cls.cpu().numpy():
                name = model.names[int(cls_id)]
                summary[name] = summary.get(name, 0) + 1

        annotated = annotate_image(frame, results)
        out.write(annotated)

    cap.release()
    out.release()

    return summary
