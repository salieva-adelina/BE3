from app.models.shop import Address, Client, Product, Supplier
from app.schemas.shop import AddressCreate, ClientCreate, ProductCreate, SupplierCreate


def address_from_dto(dto: AddressCreate) -> Address:
    return Address(country=dto.country, city=dto.city, street=dto.street)


def client_from_dto(dto: ClientCreate) -> Client:
    return Client(
        client_name=dto.client_name,
        client_surname=dto.client_surname,
        birthday=dto.birthday,
        gender=dto.gender,
        registration_date=dto.registration_date,
        address=address_from_dto(dto.address),
    )


def supplier_from_dto(dto: SupplierCreate) -> Supplier:
    return Supplier(name=dto.name, address=address_from_dto(dto.address), phone_number=dto.phone_number)


def product_from_dto(dto: ProductCreate) -> Product:
    return Product(
        name=dto.name,
        category=dto.category,
        price=dto.price,
        available_stock=dto.available_stock,
        last_update_date=dto.last_update_date,
        supplier_id=dto.supplier_id,
    )
