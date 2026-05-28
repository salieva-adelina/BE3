import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.mappers.shop import product_from_dto
from app.repositories.shop import ProductRepository, SupplierRepository
from app.schemas.shop import ProductCreate, ProductPatchStock, ProductRead

router = APIRouter(prefix="/products", tags=["products"])


@router.post("/", response_model=ProductRead, status_code=status.HTTP_201_CREATED, summary="Добавить товар")
def create_product(dto: ProductCreate, db: Session = Depends(get_db)):
    if SupplierRepository(db).get(dto.supplier_id) is None:
        raise HTTPException(status_code=400, detail="Supplier does not exist")
    return ProductRepository(db).add(product_from_dto(dto))


@router.patch("/{product_id}/stock", response_model=ProductRead, summary="Уменьшить количество товара")
def decrease_product_stock(product_id: uuid.UUID, dto: ProductPatchStock, db: Session = Depends(get_db)):
    repo = ProductRepository(db)
    product = repo.get(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    if product.available_stock < dto.decrease_by:
        raise HTTPException(status_code=400, detail="Not enough stock")
    return repo.decrease_stock(product, dto.decrease_by)


@router.get("/available", response_model=list[ProductRead], summary="Получить все доступные товары")
def get_available_products(db: Session = Depends(get_db)):
    return ProductRepository(db).list_available()


@router.get("/{product_id}", response_model=ProductRead, summary="Получить товар по id")
def get_product(product_id: uuid.UUID, db: Session = Depends(get_db)):
    product = ProductRepository(db).get(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Удалить товар по id")
def delete_product(product_id: uuid.UUID, db: Session = Depends(get_db)):
    repo = ProductRepository(db)
    product = repo.get(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    repo.delete(product)
