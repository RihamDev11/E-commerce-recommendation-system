
from algorithms.similarity import jaccard_similarity


def recommend_products(target_customer, customer_purchases, top_n=5):

    if target_customer not in customer_purchases:
        return []

    target_products = set(customer_purchases[target_customer])
    similarities = {}

    # Compare target customer with other customers
    for customer, products in customer_purchases.items():

        if customer == target_customer:
            continue

        score = jaccard_similarity(
            target_products,
            set(products)
        )

        if score > 0:
            similarities[customer] = score

    # Sort customers by similarity
    similar_customers = sorted(
        similarities.items(),
        key=lambda item: item[1],
        reverse=True
    )

    recommendations = {}

    # Collect products from similar customers
    for customer, score in similar_customers:

        for product in customer_purchases[customer]:

            if product not in target_products:
                recommendations[product] = (
                    recommendations.get(product, 0) + score
                )

    # Rank recommended products
    ranked_products = sorted(
        recommendations.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return ranked_products[:top_n]
