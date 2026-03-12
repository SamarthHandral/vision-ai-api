from fastapi import APIRouter , UploadFile
from app.utils.image_utils import read_image
from app.services.color_service import detect_color

router = APIRouter()

@router.post("/color_detect")

async def color_detect(file: UploadFile):
    image = read_image(file)

    color = detect_color(image)

    return {"Detected_color": color}
