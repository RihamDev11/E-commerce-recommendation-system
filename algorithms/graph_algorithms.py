
import networkx as nx


def build_product_graph(customer_purchases):
    graph = nx.Graph()

    # Add products as nodes
    all_products = set()

    for products in customer_purchases.values():
        all_products.update(products)

    for product in all_products:
        graph.add_node(product)

    # Connect products purchased by the same customers
    for products in customer_purchases.values():
        unique_products = list(set(products))

        for i in range(len(unique_products)):
            for j in range(i + 1, len(unique_products)):
                product_a = unique_products[i]
                product_b = unique_products[j]

                if graph.has_edge(product_a, product_b):
                    graph[product_a][product_b]["weight"] += 1
                else:
                    graph.add_edge(
                        product_a,
                        product_b,
                        weight=1
                    )

    return graph


def calculate_pagerank(graph):
    return nx.pagerank(graph, weight="weight")


def detect_communities(graph):
    if graph.number_of_edges() == 0:
        return []

    return nx.community.louvain_communities(
        graph,
        weight="weight",
        seed=42
    )
