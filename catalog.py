from dataclasses import dataclass
@dataclass(frozen=True)
class Product:
    name: str
    price: int
PRODUCTS = {"burger": Product("Burger", 25000), "pizza": Product("Pizza", 45000), "tea": Product("Tea", 5000)}
def total(items):
    return sum(PRODUCTS[key].price * qty for key, qty in items.items())
