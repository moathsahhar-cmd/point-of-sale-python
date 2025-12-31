from dataclasses import dataclass

@dataclass
class SaleLine:
    product_code: str
    qty: int
    unit_price: float
    line_total: float

@dataclass
class Sale:
    id: int | None
    datetime: str
    total: float
    paid: float
    change: float
    cashier_username: str
