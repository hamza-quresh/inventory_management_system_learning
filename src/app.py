from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models import Categories, Products, Suppliers
from pydantic_model import (
    CategoryCreate,
    ProductCreate,
    ProductOut,
    SupplierCreate,
    SupplierOut,
)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Inventory Management API")

DbSession = Annotated[Session, Depends(get_db)]


@app.get("/")
def home():
    return {"message": "Inventory API is running"}


@app.get("/products")
def get_products(db: DbSession):
    return db.query(Products).all()


@app.get("/categories")
def get_categories(db: DbSession):
    categories = db.query(Categories).all()
    return categories


@app.post("/products/{category_id}/{supplier_id}", response_model=ProductOut)
def create_a_new_product(
    category_id: int,
    supplier_id: int,
    product_create: ProductCreate,
    db: DbSession,
):

    new_product = Products(
        category_id=category_id, supplier_id=supplier_id, **product_create.model_dump()
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product


@app.post("/create/supplier", response_model=SupplierOut, status_code=201)
def create_supplier(supplier: SupplierCreate, db: DbSession):

    supply = Suppliers(**supplier.model_dump())  # pyright: ignore[reportCallIssue]

    db.add(supply)
    db.commit()
    db.refresh(supply)

    return supply


@app.get("/product/{category_id}/{supplier_id}")
def get_single_product(category_id: int, supplier_id: int, db: DbSession):

    stmt = select(Products).where(
        Products.category_id == category_id, Products.supplier_id == supplier_id
    )

    products = db.scalars(stmt).all()
    return products


@app.delete("/delete/categories/all")
def delete_all_categories(db: DbSession):

    db.execute(delete(Categories))
    db.commit()

    return {"All categories successfully deleted"}


@app.delete("/delete/categories/{category_id}")
def delete_categories(category_id: int, db: DbSession):
    category = db.get(Categories, category_id)

    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")

    db.delete(category)
    db.commit()
    return {"message": "Category deleted successfully"}


@app.post("/create/category")
def create_new_categroy(category: CategoryCreate, db: DbSession):

    new_category = Categories(**category.model_dump())
    db.add(new_category)
    db.commit()
    db.refresh(new_category)

    return {"Added a new category"}
