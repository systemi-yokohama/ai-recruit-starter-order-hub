from dataclasses import dataclass
from typing import List


@dataclass
class OrderLine:
    line_no: int
    item_code: str
    qty: int
    unit_price: int


@dataclass
class Order:
    order_no: str
    customer_code: str
    order_date: str
    lines: List[OrderLine]
