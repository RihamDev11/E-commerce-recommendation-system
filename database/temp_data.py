# database/mock_data.py => fichier de données fictives

TEMP_STATS = {
    "total_customers": 1250,
    "total_products": 430,
    "total_orders": 1580,
    "total_reviews": 980,
    "mongo_connected": False,  # Indique si la connexion à MongoDB est établie ,apres la mise en place de la base de données MongoDB, vous pouvez changer cette valeur à True pour refléter l'état réel de la connexion.
    "neo4j_connected": False,  
}

TEMP_TOP_PRODUCTS = [
    {"product_id": "P010", "category": "electronics", "sales_count": 145},
    {"product_id": "P024", "category": "computers", "sales_count": 118},
    {"product_id": "P008", "category": "home_appliances", "sales_count": 96},
    {"product_id": "P052", "category": "sports_leisure", "sales_count": 82},
    {"product_id": "P071", "category": "health_beauty", "sales_count": 74},
]

TEMP_CUSTOMERS = [
    {
        "customer_id": "C001",
        "customer_unique_id": "U001",
        "city": "sao paulo",
        "state": "SP", 
        #SP: São Paulo, RJ: Rio de Janeiro, MG: Minas Gerais
        "zip_code_prefix": "01001",
        "purchased_products": ["P001", "P010"],
    },
    {
        "customer_id": "C002",
        "customer_unique_id": "U002",
        "city": "rio de janeiro",
        "state": "RJ",
        "zip_code_prefix": "20040",
        "purchased_products": ["P001", "P025"],
    },
    {
        "customer_id": "C003",
        "customer_unique_id": "U003",
        "city": "belo horizonte",
        "state": "MG",
        "zip_code_prefix": "30110",
        "purchased_products": ["P024", "P042"],
    },
]

TEMP_PRODUCTS = [
    {"product_id": "P001", "category": "electronics", "price": 120.00},
    {"product_id": "P010", "category": "electronics", "price": 85.50},
    {"product_id": "P024", "category": "computers", "price": 450.00},
    {"product_id": "P025", "category": "electronics", "price": 60.00},
    {"product_id": "P042", "category": "computers", "price": 35.00},
]

TEMP_USER_BASED = {
    "customer_id": "U001",
    "strategy": "user_based",
    "recommendations": [
        {
            "product_id": "P025",
            "score": 0.75,
            "reason": "Acheté par des clients ayant un historique similaire (Jaccard: 0.75)",
        },
        {
            "product_id": "P042",
            "score": 0.50,
            "reason": "Acheté par des clients proches dans le graphe d'achats (Jaccard: 0.50)",
        },
    ],
}

TEMP_ITEM_BASED = {
    "customer_id": "U001",
    "strategy": "item_based",
    "recommendations": [
        {
            "product_id": "P024",
            "score": 0.82,
            "reason": "Souvent acheté avec P001 et P010 par d'autres clients",
        },
        {
            "product_id": "P025",
            "score": 0.64,
            "reason": "Co-occurrence fréquente avec les produits déjà achetés",
        },
    ],
}

TEMP_PAGERANK = [
    {"product_id": "P010", "category": "electronics", "score": 0.0482},
    {"product_id": "P001", "category": "electronics", "score": 0.0419},
    {"product_id": "P024", "category": "computers", "score": 0.0365},
]

TEMP_LOUVAIN = [
    {"community_id": 0, "members_count": 42, "dominant_category": "electronics"},
    {"community_id": 1, "members_count": 31, "dominant_category": "computers"},
    {"community_id": 2, "members_count": 19, "dominant_category": "home_appliances"},
]