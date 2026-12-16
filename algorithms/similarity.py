
def jaccard_similarity(products_a, products_b):
    """
    Calculate the Jaccard similarity between two customers.
    """

    set_a = set(products_a)
    set_b = set(products_b)

    intersection = set_a.intersection(set_b)
    union = set_a.union(set_b)

    if len(union) == 0:
        return 0.0

    return len(intersection) / len(union)


if __name__ == "__main__":
    customer_1 = ["Laptop", "Mouse"]
    customer_2 = ["Laptop", "Mouse", "Keyboard"]

    result = jaccard_similarity(customer_1, customer_2)

    print("Jaccard similarity:", result)
