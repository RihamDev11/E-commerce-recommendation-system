from pathlib import Path
from pyvis.network import Network

BASE_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = BASE_DIR / "static"


def generate_pyvis_graph(graph, pagerank_scores, category_map, max_nodes=30):
    """Generate an interactive PyVis HTML graph in static/pyvis_graph.html."""
    STATIC_DIR.mkdir(parents=True, exist_ok=True)
    output_path = STATIC_DIR / "pyvis_graph.html"

    ranked_nodes = sorted(
        graph.nodes(),
        key=lambda n: pagerank_scores.get(n, 0.0),
        reverse=True,
    )[:max_nodes]
    selected_set = set(ranked_nodes)

    net = Network(
        height="420px",
        width="100%",
        bgcolor="#ffffff",
        font_color="#1f2937",
        notebook=False,
    )
    net.barnes_hut(gravity=-3000, central_gravity=0.3, spring_length=130)

    palette = [
        "#2563eb",
        "#0d9488",
        "#d97706",
        "#7c3aed",
        "#dc2626",
        "#059669",
    ]

    for idx, node in enumerate(ranked_nodes):
        cat = category_map.get(node, "unknown")
        pr = pagerank_scores.get(node, 0.0)
        color = palette[idx % len(palette)]
        short_id = str(node)[:12]
        net.add_node(
            str(node),
            label=short_id,
            title=f"Produit: {node}\nCatégorie: {cat}\nPageRank: {pr:.6f}",
            color=color,
            size=14 + min(pr * 8000, 22),
        )

    for u, v, data in graph.edges(data=True):
        if u in selected_set and v in selected_set:
            weight = data.get("weight", 1)
            net.add_edge(
                str(u),
                str(v),
                value=weight,
                title=f"Co-achats: {weight}",
            )

    net.write_html(str(output_path), open_browser=False)
    return "/static/pyvis_graph.html"