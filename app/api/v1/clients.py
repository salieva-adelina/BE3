import uuid

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.mappers.shop import address_from_dto, client_from_dto
from app.repositories.shop import ClientRepository
from app.schemas.shop import AddressCreate, ClientCreate, ClientRead

router = APIRouter(prefix="/clients", tags=["clients"])


@router.post("/", response_model=ClientRead, status_code=status.HTTP_201_CREATED, summary="Добавить клиента")
def create_client(dto: ClientCreate, db: Session = Depends(get_db)):
    return ClientRepository(db).add(client_from_dto(dto))


@router.delete("/{client_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Удалить клиента по id")
def delete_client(client_id: uuid.UUID, db: Session = Depends(get_db)):
    repo = ClientRepository(db)
    client = repo.get(client_id)
    if client is None:
        raise HTTPException(status_code=404, detail="Client not found")
    repo.delete(client)


@router.get("/search", response_model=list[ClientRead], summary="Получить клиентов по имени и фамилии")
def get_clients_by_name(
    name: str = Query(..., min_length=1),
    surname: str = Query(..., min_length=1),
    db: Session = Depends(get_db),
):
    return ClientRepository(db).find_by_name(name, surname)


@router.get("/", response_model=list[ClientRead], summary="Получить всех клиентов")
def get_clients(
    limit: int | None = Query(None, ge=1),
    offset: int | None = Query(None, ge=0),
    db: Session = Depends(get_db),
):
    return ClientRepository(db).list(limit=limit, offset=offset)


@router.patch("/{client_id}/address", response_model=ClientRead, summary="Изменить адрес клиента")
def update_client_address(client_id: uuid.UUID, dto: AddressCreate, db: Session = Depends(get_db)):
    repo = ClientRepository(db)
    client = repo.get(client_id)
    if client is None:
        raise HTTPException(status_code=404, detail="Client not found")
    return repo.update_address(client, address_from_dto(dto))
