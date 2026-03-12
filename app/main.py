from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.routers import detect
from app.routers import ocr , face_detect , color_detect

app = FastAPI(title="Vision AI API")



app.include_router(detect.router)
app.include_router(ocr.router)
app.include_router(face_detect.router)
app.include_router(color_detect.router)

app.mount("/", StaticFiles(directory="static", html=True), name="static")