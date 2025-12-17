import cv2
from io import BytesIO
from backend.services.object_detection import model

def annotate_image(image, results):
    if results.boxes is None:
        return image

    for box, cls_id in zip(
        results.boxes.xyxy.cpu().numpy(),
        results.boxes.cls.cpu().numpy()
    ):
        x1, y1, x2, y2 = map(int, box)
        label = model.names[int(cls_id)]

        cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(
            image,
            label,
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0, 255, 0),
            2
        )
    return image

def image_to_bytes(image):
    _, buffer = cv2.imencode(".jpg", image)
    return BytesIO(buffer.tobytes())
