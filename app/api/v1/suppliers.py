import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.mappers.shop import address_from_dto, supplier_from_dto
from app.repositories.shop import SupplierRepository
from app.schemas.shop import AddressCreate, SupplierCreate, SupplierRead

router = APIRouter(prefix="/suppliers", tags=["suppliers"])


@router.post("/", response_model=SupplierRead, status_code=status.HTTP_201_CREATED, summary="Добавить поставщика")
def create_supplier(dto: SupplierCreate, db: Session = Depends(get_db)):
    try:
        return SupplierRepository(db).add(supplier_from_dto(dto))
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Supplier with this name already exists")


@router.patch("/{supplier_id}/address", response_model=SupplierRead, summary="Изменить адрес поставщика")
def update_supplier_address(supplier_id: uuid.UUID, dto: AddressCreate, db: Session = Depends(get_db)):
    repo = SupplierRepository(db)
    supplier = repo.get(supplier_id)
    if supplier is None:
        raise HTTPException(status_code=404, detail="Supplier not found")
    return repo.update_address(supplier, address_from_dto(dto))


@router.delete("/{supplier_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Удалить поставщика по id")
def delete_supplier(supplier_id: uuid.UUID, db: Session = Depends(get_db)):
    repo = SupplierRepository(db)
    supplier = repo.get(supplier_id)
    if supplier is None:
        raise HTTPException(status_code=404, detail="Supplier not found")
    repo.delete(supplier)


@router.get("/", response_model=list[SupplierRead], summary="Получить всех поставщиков")
def get_suppliers(db: Session = Depends(get_db)):
    return SupplierRepository(db).list()


@router.get("/{supplier_id}", response_model=SupplierRead, summary="Получить поставщика по id")
def get_supplier(supplier_id: uuid.UUID, db: Session = Depends(get_db)):
    supplier = SupplierRepository(db).get(supplier_id)
    if supplier is None:
        raise HTTPException(status_code=404, detail="Supplier not found")
    return supplier
