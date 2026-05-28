import uuid

from fastapi import APIRouter, Depends, File, HTTPException, Response, UploadFile, status
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from io import BytesIO

from app.db.session import get_db
from app.models.shop import Image
from app.repositories.shop import ImageRepository, ProductRepository
from app.schemas.shop import ImageRead

router = APIRouter(prefix="/images", tags=["images"])


def as_download(image_id: uuid.UUID, data: bytes) -> StreamingResponse:
    return StreamingResponse(
        BytesIO(data),
        media_type="application/octet-stream",
        headers={"Content-Disposition": f'attachment; filename="{image_id}.bin"'},
    )


@router.post("/products/{product_id}", response_model=ImageRead, status_code=status.HTTP_201_CREATED, summary="Добавить изображение товара")
async def add_image_to_product(product_id: uuid.UUID, file: UploadFile = File(...), db: Session = Depends(get_db)):
    product_repo = ProductRepository(db)
    product = product_repo.get(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    data = await file.read()
    if not data:
        raise HTTPException(status_code=400, detail="Image file is empty")

    image = Image(image=data)
    db.add(image)
    db.flush()
    product.image_id = image.id
    db.commit()
    db.refresh(image)
    return ImageRead(id=image.id, product_id=product.id)


@router.put("/{image_id}", response_model=ImageRead, summary="Изменить изображение")
async def update_image(image_id: uuid.UUID, file: UploadFile = File(...), db: Session = Depends(get_db)):
    repo = ImageRepository(db)
    image = repo.get(image_id)
    if image is None:
        raise HTTPException(status_code=404, detail="Image not found")
    data = await file.read()
    if not data:
        raise HTTPException(status_code=400, detail="Image file is empty")
    image.image = data
    repo.commit_refresh(image)
    return ImageRead(id=image.id)


@router.delete("/{image_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Удалить изображение по id")
def delete_image(image_id: uuid.UUID, db: Session = Depends(get_db)):
    repo = ImageRepository(db)
    image = repo.get(image_id)
    if image is None:
        raise HTTPException(status_code=404, detail="Image not found")
    repo.delete(image)


@router.get("/products/{product_id}", summary="Получить изображение конкретного товара")
def get_image_by_product(product_id: uuid.UUID, db: Session = Depends(get_db)):
    image = ImageRepository(db).get_by_product_id(product_id)
    if image is None:
        raise HTTPException(status_code=404, detail="Image not found")
    return as_download(image.id, image.image)


@router.get("/{image_id}", summary="Получить изображение по id")
def get_image(image_id: uuid.UUID, db: Session = Depends(get_db)):
    image = ImageRepository(db).get(image_id)
    if image is None:
        raise HTTPException(status_code=404, detail="Image not found")
    return as_download(image.id, image.image)
