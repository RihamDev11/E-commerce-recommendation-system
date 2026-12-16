
from getpass import getpass
from algorithms.similarity import jaccard_similarity
from database.connection import Neo4jConnection
from database.neo4j import get_customer_purchases
from algorithms.user_based import recommend_products

password = getpass("Neo4j password: ")

connection = Neo4jConnection(
    "bolt://localhost:7687",
    "neo4j",
    "P@ssw0rd"
)

try:
    purchases = get_customer_purchases(connection)

    if not purchases:
        print("No purchases found in Neo4j.")
    else:
        target_customer = list(purchases.keys())[0]

        recommendations = recommend_products(
            target_customer,
            purchases
        )

        print("Target customer:", target_customer)
        print("Purchased products:", purchases[target_customer])
        print("Recommended products:")

        for product, score in recommendations:
            print(product, round(score, 3))

finally:
    connection.close()
