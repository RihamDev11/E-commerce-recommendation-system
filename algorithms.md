
# NetRec E-Commerce - Graph Algorithms

## 1. Introduction

NetRec E-Commerce uses NetworkX to analyze a product graph constructed from customer purchase histories.

Products are represented as nodes.

An edge connects two products when they were purchased by the same customer.

The edge weight represents the number of customers who purchased both products.

## 2. PageRank

PageRank identifies important products in the product graph.

Products connected to other important products can receive higher PageRank scores.

### Implementation

The project uses:

- NetworkX
- Weighted product relationships
- PageRank algorithm

### Results

PageRank was successfully executed on the product graph.

The sum of PageRank scores was approximately 1.0.

The ten highest-scoring products were displayed.

## 3. Louvain Community Detection

Louvain identifies groups of products based on their connections.

Products frequently purchased together can belong to the same community.

### Implementation

The project uses NetworkX Louvain community detection.

### Results

The algorithm detected 27,220 communities in the tested graph.

The largest community contained 233 products.

Many communities contained only one product, reflecting the sparse connections in the product graph.

## 4. Conclusion

PageRank and Louvain provide additional ways to analyze purchasing relationships.

They complement the User-Based and Item-Based recommendation strategies.
