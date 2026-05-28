import uuid

from sqlalchemy.orm import Session

from app.models.shop import Address, Client, Image, Product, Supplier
from app.repositories.base import BaseRepository


class ClientRepository(BaseRepository[Client]):
    def __init__(self, db: Session):
        super().__init__(db, Client)

    def find_by_name(self, name: str, surname: str) -> list[Client]:
        return (
            self.db.query(Client)
            .filter(Client.client_name == name, Client.client_surname == surname)
            .all()
        )

    def update_address(self, client: Client, address: Address) -> Client:
        client.address.country = address.country
        client.address.city = address.city
        client.address.street = address.street
        return self.commit_refresh(client)


class SupplierRepository(BaseRepository[Supplier]):
    def __init__(self, db: Session):
        super().__init__(db, Supplier)

    def update_address(self, supplier: Supplier, address: Address) -> Supplier:
        supplier.address.country = address.country
        supplier.address.city = address.city
        supplier.address.street = address.street
        return self.commit_refresh(supplier)


class ProductRepository(BaseRepository[Product]):
    def __init__(self, db: Session):
        super().__init__(db, Product)

    def list_available(self) -> list[Product]:
        return self.db.query(Product).filter(Product.available_stock > 0).all()

    def decrease_stock(self, product: Product, decrease_by: int) -> Product:
        product.available_stock -= decrease_by
        return self.commit_refresh(product)


class ImageRepository(BaseRepository[Image]):
    def __init__(self, db: Session):
        super().__init__(db, Image)

    def get_by_product_id(self, product_id: uuid.UUID) -> Image | None:
        product = self.db.get(Product, product_id)
        if product is None or product.image_id is None:
            return None
        return self.db.get(Image, product.image_id)
