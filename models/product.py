from dataclasses import dataclass

@dataclass
class Product:
    code: str
    name: str
    price: float
    stock: int
