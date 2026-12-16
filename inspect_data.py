import json
import os

folder = "data/processed"

files = [
    "customers.json",
    "products.json",
    "orders.json",
    "reviews.json"
]

for filename in files:
    path = os.path.join(folder, filename)

    print(f"\n{'=' * 40}")
    print(filename)

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if isinstance(data, list) and data:
        sample = data[0]
    elif isinstance(data, dict):
        sample = data
    else:
        print("Empty or unexpected JSON structure")
        continue

    print("Fields:", list(sample.keys()))
    print("First record:")
    print(json.dumps(sample, indent=2, ensure_ascii=False))