from typing import Iterable
from models.product import Product

# type_1 | type_2 - аннотация типа, к-я означает, что значение либо type_1, либо type_2.
def extract_prices(products: Iterable[Product]) -> list[int | float]:
    return [p.price for p in products]