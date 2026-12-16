
from algorithms.similarity import jaccard_similarity


def recommend_products_item_based(
    target_customer,
    customer_purchases,
    top_n=5
):
    if target_customer not in customer_purchases:
        return []

    # Find customers who purchased each product
    product_customers = {}

    for customer, products in customer_purchases.items():
        for product in set(products):
            product_customers.setdefault(product, set()).add(customer)

    target_products = set(customer_purchases[target_customer])

    recommendations = {}

    # Compare products based on their shared customers
    for product in target_products:
        customers_a = product_customers[product]

        for candidate in product_customers:

            if candidate in target_products:
                continue

            customers_b = product_customers[candidate]

            score = jaccard_similarity(
                customers_a,
                customers_b
            )

            if score > 0:
                recommendations[candidate] = (
                    recommendations.get(candidate, 0) + score
                )

    ranked_products = sorted(
        recommendations.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return ranked_products[:top_n]
