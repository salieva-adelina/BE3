import uuid
from datetime import date
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.models.shop import Gender


class AddressBase(BaseModel):
    country: str = Field(..., min_length=1, max_length=80, examples=["Russia"])
    city: str = Field(..., min_length=1, max_length=80, examples=["Kazan"])
    street: str = Field(..., min_length=1, max_length=150, examples=["Baumana 1"])


class AddressCreate(AddressBase):
    pass


class AddressRead(AddressBase):
    id: uuid.UUID
    model_config = ConfigDict(from_attributes=True)


class ClientCreate(BaseModel):
    client_name: str = Field(..., min_length=1, max_length=80, examples=["Ivan"])
    client_surname: str = Field(..., min_length=1, max_length=80, examples=["Ivanov"])
    birthday: date = Field(..., examples=["2000-05-12"])
    gender: Gender = Field(..., examples=["male"])
    registration_date: date = Field(..., examples=["2026-05-29"])
    address: AddressCreate


class ClientRead(BaseModel):
    id: uuid.UUID
    client_name: str
    client_surname: str
    birthday: date
    gender: Gender
    registration_date: date
    address: AddressRead
    model_config = ConfigDict(from_attributes=True)


class SupplierCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=120, examples=["Best Supplier LLC"])
    address: AddressCreate
    phone_number: str = Field(..., min_length=5, max_length=30, examples=["+79990000000"])


class SupplierRead(BaseModel):
    id: uuid.UUID
    name: str
    address: AddressRead
    phone_number: str
    model_config = ConfigDict(from_attributes=True)


class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=120, examples=["Washing Machine X100"])
    category: str = Field(..., min_length=1, max_length=80, examples=["washing machines"])
    price: Decimal = Field(..., gt=0, examples=[34999.99])
    available_stock: int = Field(..., ge=0, examples=[15])
    last_update_date: date = Field(..., examples=["2026-05-29"])
    supplier_id: uuid.UUID

    @field_validator("price")
    @classmethod
    def price_has_two_digits(cls, value: Decimal) -> Decimal:
        return value.quantize(Decimal("0.01"))


class ProductPatchStock(BaseModel):
    decrease_by: int = Field(..., gt=0, examples=[2])


class ProductRead(BaseModel):
    id: uuid.UUID
    name: str
    category: str
    price: Decimal
    available_stock: int
    last_update_date: date
    supplier_id: uuid.UUID
    image_id: uuid.UUID | None = None
    model_config = ConfigDict(from_attributes=True)


class ImageRead(BaseModel):
    id: uuid.UUID
    product_id: uuid.UUID | None = None
