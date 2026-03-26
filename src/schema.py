from datetime import datetime

from pydantic import BaseModel


class ProductBase(BaseModel):
    name: str
    price: float
    is_available: bool = True


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    name: str | None = None
    price: float | None = None
    is_available: bool | None = None


class ProductSchema(ProductBase):
    id: int
    created_at: datetime | None = None

    class Config:
        from_attributes = True
