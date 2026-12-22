# NetRec E-Commerce —  Analytics Dashboard

**NetRec E-Commerce** - Django-based interactive interface -It visualizes an Olist-derived e-commerce dataset, compares collaborative filtering strategies, runs graph analytics (**PageRank** & **Louvain**), and renders an interactive **PyVis** product co-purchase network.

---

## Project Architecture

```text
NetRec E-Commerce/
├── algorithms/
│   ├── graph_algorithms.py     # NetworkX graph builder, PageRank & Louvain
│   ├── item_based.py           # Item-Based collaborative filtering (Jaccard)
│   └── user_based.py           # User-Based collaborative filtering (Jaccard)
├── config/
│   └── settings.py             # Django configuration 
├── dashboard/
│   ├── pyvis_graph.py          # Interactive PyVis HTML network generator
│   └── views.py                # Views for Dashboard, Customers, Recommendations & Analytics
├── data/
│   └── processed/              # Finalized Olist-derived JSON dataset
│       ├── customers.json
│       ├── orders.json
│       ├── products.json
│       └── reviews.json
├── database/
│   └── processed_loader.py     # Local JSON ingestion & data normalization
├── static/
│   └── pyvis_graph.html        # Generated interactive PyVis graph (embedded via iframe)
└── templates/
    ├── base.html
    ├── dashboard.html
    ├── customers.html
    ├── recommendations.html
    └── graph_analytics.html
```

---

## Installation & Setup

### 1. Create and activate a virtual environment (Windows PowerShell)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Install required Python packages

```powershell
pip install django python-dotenv networkx neo4j numpy pyvis
```

### 3. Verify static files configuration

In `config/settings.py`, ensure `static/` directory is registered so the generated PyVis graph loads inside the `<iframe>`:

```python
STATICFILES_DIRS = [BASE_DIR / "static"]
```

### 4. Run the Django development server

```powershell
python manage.py runserver
```

Open browser at: **http://127.0.0.1:8000/**

---

## Data Mode: Local Processed JSON (`data/processed/*.json`)

To keep the interface fast, reproducible, and independent of external or teammate-local `localhost` database instances during demos:

- `database/processed_loader.py` reads `customers.json`, `orders.json`, `products.json`, and `reviews.json` directly from `data/processed/`.
- Real dataset field names (such as `_id`, `customer_unique_id`, and nested order items) are normalized in memory for every view.
- All recommendation engines (**User-Based** & **Item-Based**) and graph algorithms (**PageRank** & **Louvain**) run directly on the loaded `purchases_map`.
- **No live MongoDB or Neo4j connection is required** to launch and present the dashboard. The team's MongoDB schemas/aggregations and Neo4j Cypher scripts (`MERGE`, multi-hop queries, `explain` / `PROFILE`) remain documented in the repository alongside this interface.

---

## Interactive Network Visualization (PyVis)

The **Graph & Analytics** page (`/graph_analytics/`) uses **PyVis** (`dashboard/pyvis_graph.py`) to turn the NetworkX product co-purchase graph into an interactive HTML/JavaScript visualization powered by `vis-network`.

- **Nodes:** Top 30 products ranked by **PageRank** score (hover to inspect the full product ID, category, and PageRank value).
- **Edges:** Product **co-purchases** — thicker edges indicate higher co-purchase frequency between two products.
- **Physics layout:** Uses `barnesHut` force-directed simulation; you can drag nodes, zoom, and pan directly inside the dashboard.
- **Performance cap:** Nodes rendered in PyVis are capped to the top 30 by PageRank, and **Louvain** communities displayed in the UI are capped to the top 100 groups (`0`–`99`) to keep page loads responsive.

---

## Dashboard Pages

| Page | Route | Description |
| :--- | :--- | :--- |
| **Dashboard** | `/` | KPI overview (customers, products, orders, reviews), top purchased products Chart.js bar chart, sales ranking, and data source status. |
| **Customers & Products** | `/customers/` | Searchable customer directory by ID, city, or state, customer profile card with purchase history, and quick link to recommendations. |
| **Recommendations** | `/recommendations/` | Side-by-side comparison of **User-Based** and **Item-Based** collaborative filtering (Jaccard similarity) with scores and explanations. |
| **Graph & Analytics** | `/graph_analytics/` | Interactive **PyVis** co-purchase network, **PageRank** top influential products table, and **Louvain** community detection table (top 100 groups). |

---

## Troubleshooting

- ** Make sure `(venv)` is activated before running `pip install ...` and `python manage.py runserver`.
- **PyVis graph not showing or inner scrollbars appearing**: Confirm `static/pyvis_graph.html` is generated when visiting `/graph_analytics/` and that the `<iframe>` height is slightly taller than `#mynetwork` inside `pyvis_graph.py`.

## Github commands

git status  
git checkout __dir__
git add .
git commit -m "blablabla" 
git branch -m django  
git remote add origin __repo__
git fetch origin  
git pull origin django --allow-unrelated-histories --no-rebase   
git push -u origin django  
git merge origin/neo4j --no-off  

//Esc + :wq