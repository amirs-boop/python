from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.database import get_db
from src.models import Product
from src.schema import ProductCreate, ProductSchema, ProductUpdate


product_router = APIRouter(
    prefix="/products",
    tags=["Products"],
)

@product_router.get("/", response_model=List[ProductSchema])
def get_products(db: Session = Depends(get_db)) -> List[ProductSchema]:
    return db.query(Product).all()

@product_router.get("/{id}", response_model=ProductSchema)
def get_product(id: int, db: Session = Depends(get_db)) -> ProductSchema:
    product = db.get(Product, id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@product_router.post("/", response_model=ProductSchema)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
) -> ProductSchema:
    new_product = Product(**product.model_dump(exclude_unset=True))
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

@product_router.put("/{id}", response_model=ProductSchema)
def update_product(
    id: int,
    product: ProductUpdate,
    db: Session = Depends(get_db)
) -> ProductSchema:
    existing = db.get(Product, id)
    if not existing:
        raise HTTPException(status_code=404, detail="Product not found")

    update_data = product.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(existing, key, value)

    db.commit()
    db.refresh(existing)
    return existing

@product_router.delete("/{id}")
def delete_product(id: int, db: Session = Depends(get_db)) -> dict:
    product = db.get(Product, id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    db.delete(product)
    db.commit()
    return {"message": "product has been deleted"}
