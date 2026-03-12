from ultralytics import YOLO

model = YOLO("yolov8n.pt")

def detect_objects(image):

    results = model(image)

    detections = []

    for r in results:

        for box in r.boxes:

            detections.append({
                "label": model.names[int(box.cls)],
                "confidence": float(box.conf),
                "bbox": box.xyxy.tolist()[0]
            })

    return detections