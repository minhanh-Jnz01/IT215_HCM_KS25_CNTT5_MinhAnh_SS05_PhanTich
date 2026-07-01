from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator

app = FastAPI(title="Product Update API")


products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "stock": 5}
]


class ProductUpdate(BaseModel):
    code: str = Field(..., min_length=1)
    name: str = Field(..., min_length=1)
    price: float = Field(..., gt=0)
    stock: int = Field(..., ge=0)

    @field_validator("code")
    @classmethod
    def validate_code(cls, value):
        if value.strip() == "":
            raise ValueError("Product code cannot be empty")
        return value.strip().upper()

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        if value.strip() == "":
            raise ValueError("Product name cannot be empty")
        return value.strip()


@app.get("/")
def home():
    return {
        "message": "Product Update API"
    }


@app.get("/products")
def get_products():
    return products


@app.put("/products/{product_id}")
def update_product(product_id: int, product_update: ProductUpdate):
    product_found = None

    for product in products:
        if product["id"] == product_id:
            product_found = product
            break

    if product_found is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    for product in products:
        if product["code"] == product_update.code and product["id"] != product_id:
            raise HTTPException(
                status_code=400,
                detail="Product code already exists"
            )

    product_found["code"] = product_update.code
    product_found["name"] = product_update.name
    product_found["price"] = product_update.price
    product_found["stock"] = product_update.stock

    return {
        "message": "Cập nhật sản phẩm thành công",
        "data": product_found
    }