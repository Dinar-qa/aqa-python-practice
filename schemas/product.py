from pydantic import BaseModel

class Product(BaseModel):

    id: int
    title: str
    price: float
    stock: int
    tags: list[str]
