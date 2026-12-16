
def get_customer_purchases(connection):
    query = """
    MATCH (c:Customer)-[:PLACED]->(:Order)-[:CONTAINS]->(p:Product)
    RETURN
        c.customer_unique_id AS customer,
        collect(DISTINCT p.product_id) AS products
    """

    with connection.driver.session() as session:
        result = session.run(query)
        purchases = {}

        for record in result:
            customer = record["customer"]
            products = record["products"]
            purchases[customer] = products

    return purchases
