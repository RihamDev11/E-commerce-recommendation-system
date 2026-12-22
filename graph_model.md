# NetRec E-Commerce - Neo4j Graph Model

## 1. Introduction

NetRec E-Commerce uses Neo4j as a graph database to represent relationships between customers, products, orders, sellers, and categories.

The objective is to analyze customer purchasing behavior and support product recommendations.

## 2. Nodes

The graph contains the following node types:

| Node     | Properties |
|----------|----------------|
| Customer | customer_unique_id, city, state |
| Product  | product_id, category, attributes_json |
| Order    | order_id, status, order_date |
| Category | category_name |
| Seller   | seller_id |
| Review   | review_id, score, review_date |

## 3. Relationships

The graph contains these relationships:

- Customer -[:PLACED]-> Order
- Order -[:CONTAINS]-> Product
- Product -[:BELONGS_TO]-> Category
- Product -[:SOLD_BY]-> Seller
- Order -[:HAS_REVIEW]-> Review
- Customer -[:REVIEWED]-> Product

## 4. Constraints

Uniqueness constraints are created for important identifiers:

- Customer.customer_unique_id
- Product.product_id
- Order.order_id
- Category.category_name
- Seller.seller_id
- Review.review_id

These constraints help prevent duplicate nodes.

## 5. Graph Statistics

The imported dataset contains approximately:

- 270,080 nodes
- 479,316 relationships

The graph is populated using data synchronized from MongoDB.

## 6. Purpose

This graph model makes it possible to:

- Analyze customer purchases.
- Identify popular products.
- Find customers with similar purchasing behavior.
- Discover relationships between products.
- Support recommendation algorithms.
