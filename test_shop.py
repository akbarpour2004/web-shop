
from shop import Product, find_by_name

products = [
    Product("001", "Laptop", 1000),
    Product("002", "Phone", 500)
]

result = find_by_name(products, "lap")

assert len(result) == 1
assert result[0].name == "Laptop"
