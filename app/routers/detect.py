from fastapi import APIRouter, UploadFile
from app.utils.image_utils import read_image
from app.utils.draw_utils import draw_boxes
from app.utils.encode_utils import encode_image
from app.services.yolo_service import detect_objects

router = APIRouter()

@router.post("/detect")

async def detect(file: UploadFile):

    image = read_image(file)

    detections = detect_objects(image)

    annotated = draw_boxes(image, detections)

    encoded_image = encode_image(annotated)

    return {
        "objects": detections,
        "image": encoded_image
    }