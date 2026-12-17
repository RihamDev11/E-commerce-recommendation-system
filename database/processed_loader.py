import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"


def _load_json_list(filename):
    path = PROCESSED_DIR / filename
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    return data if isinstance(data, list) else []


def load_processed_dataset():
    customers_raw = _load_json_list("customers.json")
    orders_raw = _load_json_list("orders.json")
    products_raw = _load_json_list("products.json")
    reviews_raw = _load_json_list("reviews.json")

    customers_by_uid = {}
    customer_id_to_uid = {}

    for c in customers_raw:
        cid = c.get("_id") or c.get("customer_id") or "-"
        uid = c.get("customer_unique_id") or cid
        if cid:
            customer_id_to_uid[cid] = uid
        if uid:
            customers_by_uid.setdefault(
                uid,
                {
                    "customer_id": cid,
                    "customer_unique_id": uid,
                    "city": c.get("city", "N/A"),
                    "state": c.get("state", "-"),
                    "zip_code_prefix": c.get("zip_code_prefix", "-"),
                    "purchased_products": [],
                },
            )

    product_sales = {}
    product_prices = {}

    for order in orders_raw:
        uid = order.get("customer_unique_id") or customer_id_to_uid.get(
            order.get("customer_id")
        )
        for item in order.get("order_items") or []:
            pid = item.get("product_id")
            if not pid:
                continue
            product_sales[pid] = product_sales.get(pid, 0) + 1
            if "price" in item and item["price"] is not None:
                product_prices[pid] = item["price"]

            if uid:
                customers_by_uid.setdefault(
                    uid,
                    {
                        "customer_id": order.get("customer_id", "-"),
                        "customer_unique_id": uid,
                        "city": "N/A",
                        "state": "-",
                        "zip_code_prefix": "-",
                        "purchased_products": [],
                    },
                )
                if pid not in customers_by_uid[uid]["purchased_products"]:
                    customers_by_uid[uid]["purchased_products"].append(pid)

    products = []
    for p in products_raw:
        pid = p.get("_id") or p.get("product_id") or "P_UNKNOWN"
        products.append(
            {
                "product_id": pid,
                "category": p.get("category", "unknown"),
                "price": product_prices.get(pid, 0.0),
                "sales_count": product_sales.get(pid, 0),
                "attributes": p.get("attributes", {}),
            }
        )

    top_products = sorted(
        products, key=lambda x: x["sales_count"], reverse=True
    )[:5]

    purchases_map = {
        uid: info["purchased_products"]
        for uid, info in customers_by_uid.items()
        if info["purchased_products"]
    }

    stats = {
        "total_customers": len(customers_by_uid),
        "total_products": len(products),
        "total_orders": len(orders_raw),
        "total_reviews": len(reviews_raw),
    }

    return {
        "stats": stats,
        "customers": list(customers_by_uid.values()),
        "products": products,
        "top_products": top_products,
        "purchases_map": purchases_map,
    }