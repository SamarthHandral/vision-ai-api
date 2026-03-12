from fastapi import APIRouter, UploadFile
from app.utils.image_utils import read_image
from app.utils.draw_ocr import draw_ocr_boxes
from app.utils.encode_utils import encode_image
from app.services.ocr_service import extract_text

router = APIRouter()

@router.post("/ocr")

async def ocr(file: UploadFile):

    image = read_image(file)

    text = extract_text(image)

    annotated = draw_ocr_boxes(image, text)

    encoded_image = encode_image(annotated)

    return {
        "text": text,
        "image": encoded_image
    }