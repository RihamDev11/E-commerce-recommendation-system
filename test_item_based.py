
from algorithms.item_based import recommend_products_item_based

purchases = {
    "C001": ["Laptop", "Mouse"],
    "C002": ["Laptop", "Mouse", "Keyboard"],
    "C003": ["Laptop", "Mouse", "Headphones"],
    "C004": ["Phone", "Charger"]
}

result = recommend_products_item_based("C001", purchases)

print("Item-Based recommendations for C001:")

for product, score in result:
    print(product, round(score, 3))
