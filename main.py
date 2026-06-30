from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]

class Product(BaseModel):
    id: int
    name: str = Field(...)
    price: float = Field(..., gt=0)

@app.post("/products", status_code=201)
def create_product(product: Product):
    products.append(product)
    return {"message": "Sản phẩm được tạo thành công", "data": product}

@app.get("/products", status_code=200)
def get_products():
    return {"message": "Lấy dữ liệu thành công", "data": products}

@app.delete("/products/{product_id}", status_code=200)
def delete_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            return {"message": "Sản phẩm đã được xóa", "data": products}
    raise HTTPException(status_code=404, detail="Product not found")