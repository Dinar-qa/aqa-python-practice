from pydantic import BaseModel


class Product(BaseModel):
    id: int
    title: str
    price: float
    stock: int
    tags: list[str]


class ProductsResponse(BaseModel):
    products: list[Product]
    total: int
    skip: int
    limit: int
