from pydantic import BaseModel, ConfigDict, Field


class CategoryCreate(BaseModel):
    # category_id: int
    category_name: str = Field(min_length=1, max_length=100)


class ProductCreate(BaseModel):
    product_name: str
    # category_id: int
    # supplier_id: int
    price: float = Field(gt=0)


class SupplierCreate(BaseModel):
    supplier_name: str
    email: str


class SupplierOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    supplier_id: int
    supplier_name: str
    email: str | None = None


class CategoryOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    category_id: int
    category_name: str


class ProductOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    product_id: int
    product_name: str
    price: float
    category_id: int | None = None
    supplier_id: int | None = None
