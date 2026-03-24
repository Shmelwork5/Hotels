from fastapi import APIRouter, UploadFile, File
import shutil

from app.tasks.tasks import process_pic

router = APIRouter(
    prefix="/images",
    tags=["Загрузка картинок"]
)
@router.post("/hotels")
async def add_hotel_image(name:int, file: UploadFile ):
    with open (f"app/static/images/{name}.webp", "wb+") as f:
        shutil.copyfileobj(file.file, f)
    process_pic.delay(f"app/static/images/{name}.webp")

