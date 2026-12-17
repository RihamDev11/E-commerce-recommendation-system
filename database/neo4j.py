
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
#---------------------------------
import os
from database.connection import Neo4jConnection
def get_neo4j_connection():
    uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    username = os.getenv("NEO4J_USERNAME", "neo4j")
    password = os.getenv("NEO4J_PASSWORD", "password")

    return Neo4jConnection(uri, username, password)

def check_neo4j_status():
    connection = None
    try:
        connection = get_neo4j_connection()
        connection.verify_connection()
        return True
    except Exception as error:
        print("Neo4j connection failed:", error)
        return False
    finally:
        if connection:
            connection.close()
            
def get_neo4j_graph_counts(connection):
    query = """
    OPTIONAL MATCH (c:Customer) WITH count(DISTINCT c) AS customers
    OPTIONAL MATCH (p:Product) WITH customers, count(DISTINCT p) AS products
    OPTIONAL MATCH (o:Order) WITH customers, products, count(DISTINCT o) AS orders
    OPTIONAL MATCH (:Customer)-[r:REVIEWED]->(:Product)
    RETURN customers, products, orders, count(r) AS reviews
    """

    with connection.driver.session() as session:
        record = session.run(query).single()
        if not record:
            return 0, 0, 0, 0
        return {
            "customers": record["customers"],
            "products": record["products"],
            "orders": record["orders"],
            "reviews": record["reviews"]
        }

def get_top_products_neo4j(connection,limit=5):
    query = """
    MATCH (:Order)-[:CONTAINS]->(p:Product)
    RETURN p.product_id AS product_id, coalesce(p.category, 'unknown') AS category, count(*) AS sales_count
    ORDER BY sales_count DESC
    LIMIT $limit
    """

    with connection.driver.session() as session:
        result = session.run(query, limit=limit)
        top_products = [{"product_id": record["product_id"], "category": record["category"], "sales_count": record["sales_count"]} for record in result]
    
    return top_products