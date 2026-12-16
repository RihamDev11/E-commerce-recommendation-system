import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

import json
from pathlib import Path
from getpass import getpass

from database.connection import Neo4jConnection

DATA_DIR = BASE_DIR / "data" / "processed"
BATCH_SIZE = 1000


def load_json(filename):
    path = DATA_DIR / filename
    print(f"Reading {filename}...")
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def chunks(records, size=BATCH_SIZE):
    for start in range(0, len(records), size):
        yield records[start:start + size]


def write_batches(connection, query, records):
    total = len(records)

    with connection.driver.session() as session:
        for batch in chunks(records):
            session.execute_write(
                lambda tx, rows: tx.run(query, rows=rows).consume(),
                batch
            )

    print(f"Imported {total} records.")


def create_constraints(connection):
    queries = [
        "CREATE CONSTRAINT customer_id IF NOT EXISTS "
        "FOR (c:Customer) REQUIRE c.customer_unique_id IS UNIQUE",

        "CREATE CONSTRAINT product_id IF NOT EXISTS "
        "FOR (p:Product) REQUIRE p.product_id IS UNIQUE",

        "CREATE CONSTRAINT order_id IF NOT EXISTS "
        "FOR (o:Order) REQUIRE o.order_id IS UNIQUE",

        "CREATE CONSTRAINT category_name IF NOT EXISTS "
        "FOR (c:Category) REQUIRE c.category_name IS UNIQUE",

        "CREATE CONSTRAINT seller_id IF NOT EXISTS "
        "FOR (s:Seller) REQUIRE s.seller_id IS UNIQUE",

        "CREATE CONSTRAINT review_id IF NOT EXISTS "
        "FOR (r:Review) REQUIRE r.review_id IS UNIQUE"
    ]

    with connection.driver.session() as session:
        for query in queries:
            session.run(query).consume()

    print("Constraints created.")


def import_customers(connection):
    records = load_json("customers.json")

    query = """
    UNWIND $rows AS row
    MERGE (c:Customer {
        customer_unique_id: row.customer_unique_id
    })
    SET c.city = row.city,
        c.state = row.state
    """

    write_batches(connection, query, records)


def import_products(connection):
    records = load_json("products.json")

    query = """
    UNWIND $rows AS row
    MERGE (p:Product {product_id: row._id})
    SET p.category = row.category,
        p.attributes_json = toString(row.attributes)

    WITH p, row
    WHERE row.category IS NOT NULL
    MERGE (cat:Category {category_name: row.category})
    MERGE (p)-[:BELONGS_TO]->(cat)
    """

    write_batches(connection, query, records)


def import_orders(connection):
    records = load_json("orders.json")

    query = """
    UNWIND $rows AS row

    MERGE (o:Order {order_id: row._id})
    SET o.status = row.status,
        o.order_date = row.order_purchase_timestamp

    WITH row, o
    MATCH (c:Customer {
        customer_unique_id: row.customer_unique_id
    })
    MERGE (c)-[:PLACED]->(o)

    WITH row, o
    UNWIND row.order_items AS item

    MERGE (p:Product {product_id: item.product_id})
    MERGE (o)-[r:CONTAINS {
        order_item_id: item.order_item_id
    }]->(p)
    SET r.price = item.price,
        r.freight_value = item.freight_value

    WITH item, p
    WHERE item.seller_id IS NOT NULL
    MERGE (s:Seller {seller_id: item.seller_id})
    MERGE (p)-[:SOLD_BY]->(s)
    """

    write_batches(connection, query, records)


def import_reviews(connection):
    records = load_json("reviews.json")

    query = """
    UNWIND $rows AS row

    MATCH (o:Order {order_id: row.order_id})

    MERGE (r:Review {review_id: row.review_id})
    SET r.review_score = row.review_score,
        r.review_creation_date = row.review_creation_date

    MERGE (o)-[:HAS_REVIEW]->(r)

    WITH o, row
    MATCH (c:Customer)-[:PLACED]->(o)
    MATCH (o)-[:CONTAINS]->(p:Product)

    MERGE (c)-[rel:REVIEWED]->(p)
    SET rel.rating = row.review_score,
        rel.review_date = row.review_creation_date
    """

    write_batches(connection, query, records)


def show_statistics(connection):
    query = """
    MATCH (n)
    WITH labels(n) AS node_labels, count(n) AS total
    RETURN node_labels, total
    ORDER BY node_labels
    """

    with connection.driver.session() as session:
        print("\nNEO4J NODE COUNTS")
        for record in session.run(query):
            print(record["node_labels"], record["total"])

        result = session.run(
            "MATCH ()-[r]->() RETURN count(r) AS total"
        ).single()

        print("\nTotal relationships:", result["total"])


def main():
    password = getpass("Neo4j password: ")

    connection = Neo4jConnection(
        "bolt://localhost:7687",
        "neo4j",
        password
    )

    try:
        connection.verify_connection()

        print("\nStarting MongoDB JSON to Neo4j synchronization...")

        create_constraints(connection)
        import_customers(connection)
        import_products(connection)
        import_orders(connection)
        import_reviews(connection)

        show_statistics(connection)

        print("\nSynchronization completed!")

    except Exception as error:
        print("\nSynchronization failed:", error)
        raise

    finally:
        connection.close()


if __name__ == "__main__":
    main()
