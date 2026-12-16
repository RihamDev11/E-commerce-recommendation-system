
from getpass import getpass

from database.connection import Neo4jConnection
from database.neo4j import get_customer_purchases

from algorithms.graph_algorithms import (
    build_product_graph,
    calculate_pagerank,
    detect_communities
)


password = getpass("Neo4j password: ")

connection = Neo4jConnection(
    "bolt://localhost:7687",
    "neo4j",
    password
)

try:
    # STEP 1: Retrieve purchase data
    purchases = get_customer_purchases(connection)

    # STEP 2: Build product graph
    graph = build_product_graph(purchases)

    print("\n========== PRODUCT GRAPH ==========")
    print("Nodes:", graph.number_of_nodes())
    print("Relationships:", graph.number_of_edges())

    # STEP 3: Calculate PageRank
    print("\n========== PAGERANK ==========")

    scores = calculate_pagerank(graph)

    top_products = sorted(
        scores.items(),
        key=lambda item: item[1],
        reverse=True
    )[:10]

    for product, score in top_products:
        print(f"Product: {product} | Score: {score:.8f}")

    print("Total PageRank score:", sum(scores.values()))

    # STEP 4: Detect Louvain communities
    print("\n========== LOUVAIN COMMUNITY DETECTION ==========")

    communities = detect_communities(graph)

    sizes = [len(community) for community in communities]

    print("Total communities:", len(communities))
    print("Largest community:", max(sizes) if sizes else 0)

    singletons = sum(1 for size in sizes if size == 1)

    print("Communities with one product:", singletons)

    print("\nFirst 10 communities:")

    for i, community in enumerate(communities[:10], start=1):
        print(f"Community {i}: {list(community)[:5]}")

finally:
    connection.close()
    print("\nNeo4j connection closed.")
