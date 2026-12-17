import json
from django.shortcuts import render
from database.neo4j import (
    check_neo4j_status,
    get_customer_purchases,
    get_neo4j_connection,
    get_neo4j_graph_counts,
    get_top_products_neo4j
)
from algorithms.graph_algorithms import (
    build_product_graph,
    calculate_pagerank,
    detect_communities,
)
from algorithms.item_based import recommend_products_item_based
from algorithms.user_based import recommend_products
from database.processed_loader import load_processed_dataset
from dashboard.pyvis_graph import generate_pyvis_graph
#leave it for buckup in case the connection to database didn't work
from database.temp_data import ( 
    TEMP_CUSTOMERS,
    TEMP_ITEM_BASED,
    TEMP_LOUVAIN,
    TEMP_PAGERANK,
    TEMP_PRODUCTS,
    TEMP_STATS,
    TEMP_TOP_PRODUCTS,
    TEMP_USER_BASED,
)

def _get_dataset():
    """Charge data/processed/*.json and complete with mock_data.py if needed."""
    processed = load_processed_dataset()

    stats = TEMP_STATS.copy()
    stats["neo4j_connected"] = False
    stats["data_source"] = "JSON local"

    p_stats = processed["stats"]
    if (
        p_stats["total_customers"] > 0
        or p_stats["total_products"] > 0
        or p_stats["total_orders"] > 0
        or p_stats["total_reviews"] > 0
    ):
        stats["total_customers"] = p_stats["total_customers"]
        stats["total_products"] = p_stats["total_products"]
        stats["total_orders"] = p_stats["total_orders"]
        stats["total_reviews"] = p_stats["total_reviews"]

    customers = processed["customers"] or TEMP_CUSTOMERS
    products = processed["products"] or TEMP_PRODUCTS
    top_products = processed["top_products"] or TEMP_TOP_PRODUCTS
    purchases_map = processed["purchases_map"] or {
        c["customer_unique_id"]: c["purchased_products"]
        for c in TEMP_CUSTOMERS
        if c.get("purchased_products")
    }

    return {
        "stats": stats,
        "customers": customers,
        "products": products,
        "top_products": top_products,
        "purchases_map": purchases_map,
    }


def _format_recs(raw_tuples, reason_prefix):
    return [
        {
            "product_id": product_id,
            "score": round(float(score), 4),
            "reason": f"{reason_prefix} (cumulative score : {round(float(score), 4)})",
        }
        for product_id, score in raw_tuples
    ]


def dashboard_view(request):
    dataset = _get_dataset()
    top_products = dataset["top_products"]

    context = {
        "active_page": "dashboard",
        "stats": dataset["stats"],
        "top_products": top_products,
        "chart_labels_json": json.dumps([p["product_id"] for p in top_products]),
        "chart_values_json": json.dumps([p["sales_count"] for p in top_products]),
    }
    return render(request, "dashboard.html", context)


def customers_view(request):
    dataset = _get_dataset()
    query = request.GET.get("q", "").strip().lower()
    selected_id = request.GET.get("customer_id", "")

    customers = dataset["customers"]
    if query:
        customers = [
            c
            for c in customers
            if query in str(c.get("customer_unique_id", "")).lower()
            or query in str(c.get("customer_id", "")).lower()
            or query in str(c.get("city", "")).lower()
            or query in str(c.get("state", "")).lower()
        ]

    selected_customer = next(
        (c for c in customers if c["customer_unique_id"] == selected_id),
        customers[0] if customers else None,
    )

    products = dataset["products"]
    categories = sorted({p["category"] for p in products if p.get("category")})

    context = {
        "active_page": "customers",
        "stats": dataset["stats"],
        "customers": customers[:100],
        "selected_customer": selected_customer,
        "products": products[:100],
        "categories": categories,
        "search_query": query,
    }
    return render(request, "customers.html", context)


def recommendations_view(request):
    dataset = _get_dataset()
    customers = dataset["customers"]
    purchases_map = dataset["purchases_map"]

    default_customer_id = (
        customers[0]["customer_unique_id"] if customers else "U001"
    )
    selected_customer_id = (
        request.GET.get("customer_id")
        or request.POST.get("customer_id")
        or default_customer_id
    )
    strategy = request.POST.get("strategy", "both")

    selected_customer = next(
        (c for c in customers if c["customer_unique_id"] == selected_customer_id),
        customers[0] if customers else TEMP_CUSTOMERS[0],
    )
    target_id = selected_customer["customer_unique_id"]

    user_recs = []
    item_recs = []

    if strategy in ("both", "user_based"):
        raw_user = recommend_products(target_id, purchases_map, top_n=5)
        user_recs = _format_recs(
            raw_user,
            "Recommended via similar clients ",
        )

    if strategy in ("both", "item_based"):
        raw_item = recommend_products_item_based(target_id, purchases_map, top_n=5)
        item_recs = _format_recs(
            raw_item,
            "Recommended by co-purchase of products ",
        )

    context = {
        "active_page": "recommendations",
        "stats": dataset["stats"],
        "customers": customers[:200],
        "selected_customer": selected_customer,
        "strategy": strategy,
        "user_recs": user_recs,
        "item_recs": item_recs,
    }
    return render(request, "recommendations.html", context)


def graph_analytics_view(request):
    #graph_purchases= _limit_purchases_for_graph(dataset["purchases_map"], max_customers=1500, max_items_per_customer=10)
    dataset = _get_dataset()
    purchases_map = dataset["purchases_map"]
    product_category_map = {
        p["product_id"]: p["category"] for p in dataset["products"]
    }

    graph = build_product_graph(purchases_map)
    pr_scores = calculate_pagerank(graph) if graph.number_of_nodes() > 0 else {}
    ranked_pr = sorted(pr_scores.items(), key=lambda x: x[1], reverse=True)[:30]

    pagerank_results = [
        {
            "product_id": pid,
            "category": product_category_map.get(pid, "unknown"),
            "score": round(float(score), 6),
        }
        for pid, score in ranked_pr
    ]

    raw_communities = detect_communities(graph)
    
    # 🤦‍♂️🤦‍♂️🤦‍♂️ Trier éventuellement par taille décroissante ou garder l'ordre tel quel, puis limiter à 100 groupes temporairement---
    #limited_communities = raw_communities[:100]
    # list just the communities with more than 1 product, sorted from largest to smallest
    multi_product_communities = sorted(
        (comm for comm in raw_communities if len(comm) > 1),
        key=len,
        reverse=True,
    )[:30]
    louvain_communities = []
    for idx, comm_products in enumerate(multi_product_communities, start=1):
        categories = [
            product_category_map.get(pid, "unknown") for pid in comm_products
        ]
        dominant_category = (
            max(set(categories), key=categories.count) if categories else "unknown"
        )
        louvain_communities.append(
            {
                "community_id": idx,
                "members_count": len(comm_products),
                "dominant_category": f"{dominant_category} ({len(comm_products)} products)",
            }
        )

    pyvis_url = None
    if graph.number_of_nodes() > 0:
        pyvis_url = generate_pyvis_graph(
            graph, pr_scores, product_category_map, max_nodes=30
        )

    context = {
        "active_page": "analytics",
        "stats": dataset["stats"],
        "pagerank_results": pagerank_results or TEMP_PAGERANK,
        "louvain_communities": louvain_communities or TEMP_LOUVAIN,
        "pyvis_url": pyvis_url,
    }
    return render(request, "graph_analytics.html", context)