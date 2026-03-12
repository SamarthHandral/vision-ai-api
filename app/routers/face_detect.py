from fastapi import APIRouter, UploadFile
from app.utils.image_utils import read_image
from app.services.face_service import detect_faces

router = APIRouter()

@router.post("/face_detect")

async def face_detect(file: UploadFile):

    image = read_image(file)

    detections = detect_faces(image)

    return {"Bounding_box": detections}