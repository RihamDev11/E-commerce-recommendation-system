
from getpass import getpass

from database.connection import Neo4jConnection
from database.neo4j import get_customer_purchases

from algorithms.user_based import recommend_products
from algorithms.item_based import recommend_products_item_based


# Connect to Neo4j
password = getpass("Neo4j password: ")

connection = Neo4jConnection(
    "bolt://localhost:7687",
    "neo4j",
    password
)

try:
    # Retrieve customer purchases
    purchases = get_customer_purchases(connection)

    if not purchases:
        print("No purchase data found.")

    else:
        target_customer = "4cba4382020c8e217faee72173ecb0fc"
        if target_customer not in purchases:
            print("Target customer not found!")

        else:
            print("\nCustomer:", target_customer)
            print("Purchased products:", purchases[target_customer])

            # =================================
            # DATA DIAGNOSTICS
            # =================================

            target_products = set(purchases[target_customer])

            shared_customers = 0

            for customer, products in purchases.items():

                if customer == target_customer:
                    continue

                if target_products.intersection(set(products)):
                    shared_customers += 1

            print("\n--- DATA DIAGNOSTICS ---")
            print("Total customers:", len(purchases))
            print("Target products:", len(target_products))
            print(
                "Other customers sharing at least one product:",
                shared_customers
            )

            # Build product-customer relationships
            product_customers = {}

            for customer, products in purchases.items():

                for product in set(products):
                    product_customers.setdefault(
                        product, set()
                    ).add(customer)

            # Count product pairs sharing customers
            shared_product_pairs = 0

            for product in target_products:

                for candidate in product_customers:

                    if candidate in target_products:
                        continue

                    common_customers = (
                        product_customers[product]
                        .intersection(product_customers[candidate])
                    )

                    if common_customers:
                        shared_product_pairs += 1

            print(
                "Product pairs with shared customers:",
                shared_product_pairs
            )

            print("-------------------------")

            # =================================
            # USER-BASED RECOMMENDATIONS
            # =================================

            user_results = recommend_products(
                target_customer,
                purchases
            )

            print("\nUSER-BASED RECOMMENDATIONS")

            if user_results:
                for product, score in user_results:
                    print(product, round(score, 3))
            else:
                print("No recommendations found.")

            # =================================
            # ITEM-BASED RECOMMENDATIONS
            # =================================

            item_results = recommend_products_item_based(
                target_customer,
                purchases
            )

            print("\nITEM-BASED RECOMMENDATIONS")

            if item_results:
                for product, score in item_results:
                    print(product, round(score, 3))
            else:
                print("No recommendations found.")

finally:
    connection.close()
    print("\nNeo4j connection closed.")
