# dashboard/views.py
import json
from django.shortcuts import render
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


def dashboard_view(request):
    context = {
        "active_page": "dashboard",
        "stats": TEMP_STATS,
        "top_products": TEMP_TOP_PRODUCTS,
        "chart_labels_json": json.dumps([p["product_id"] for p in TEMP_TOP_PRODUCTS]),
        "chart_values_json": json.dumps([p["sales_count"] for p in TEMP_TOP_PRODUCTS]),
    }
    return render(request, "dashboard.html", context)


def customers_view(request):
    query = request.GET.get("q", "").strip().lower()
    selected_id = request.GET.get("customer_id", "")

    customers = TEMP_CUSTOMERS
    if query:
        customers = [
            c for c in customers
            if query in c["customer_unique_id"].lower()
            or query in c["city"].lower()
            or query in c["state"].lower()
        ]

    selected_customer = next(
        (c for c in TEMP_CUSTOMERS if c["customer_unique_id"] == selected_id),
        TEMP_CUSTOMERS[0] if TEMP_CUSTOMERS else None,
    )

    categories = sorted({p["category"] for p in TEMP_PRODUCTS})

    context = {
        "active_page": "customers",
        "stats": TEMP_STATS,
        "customers": customers,
        "selected_customer": selected_customer,
        "products": TEMP_PRODUCTS,
        "categories": categories,
        "search_query": query,
    }
    return render(request, "customers.html", context)


def recommendations_view(request):
    selected_customer_id = request.GET.get("customer_id") or request.POST.get("customer_id") or "U001"
    strategy = request.POST.get("strategy", "both")

    selected_customer = next(
        (c for c in TEMP_CUSTOMERS if c["customer_unique_id"] == selected_customer_id),
        TEMP_CUSTOMERS[0],
    )

    user_recs = TEMP_USER_BASED["recommendations"] if strategy in ("both", "user_based") else []
    item_recs = TEMP_ITEM_BASED["recommendations"] if strategy in ("both", "item_based") else []

    context = {
        "active_page": "recommendations",
        "stats": TEMP_STATS,
        "customers": TEMP_CUSTOMERS,
        "selected_customer": selected_customer,
        "strategy": strategy,
        "user_recs": user_recs,
        "item_recs": item_recs,
    }
    return render(request, "recommendations.html", context)


def graph_analytics_view(request):
    context = {
        "active_page": "analytics",
        "stats": TEMP_STATS,
        "pagerank_results": TEMP_PAGERANK,
        "louvain_communities": TEMP_LOUVAIN,
    }
    return render(request, "graph_analytics.html", context)