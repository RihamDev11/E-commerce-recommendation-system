
# NetRec E-Commerce - Recommendation System

## 1. Introduction

NetRec E-Commerce implements two collaborative filtering strategies to recommend products to customers.

The recommendations are based on customer purchasing history stored in Neo4j.

## 2. User-Based Collaborative Filtering

The User-Based approach recommends products based on similarities between customers.

### Steps

1. Retrieve products purchased by each customer.
2. Compare customers using Jaccard similarity.
3. Identify customers with similar purchasing histories.
4. Find products purchased by similar customers but not by the target customer.
5. Rank recommendations by accumulated similarity scores.

### Jaccard Similarity

Jaccard similarity measures the overlap between two sets:

J(A,B) = |A intersection B| / |A union B|

A higher score indicates greater similarity.

## 3. Item-Based Collaborative Filtering

The Item-Based approach recommends products based on relationships between products.

### Steps

1. Identify customers who purchased each product.
2. Compare products using their customer sets.
3. Calculate Jaccard similarity between products.
4. Identify products related to the target customer's purchases.
5. Rank recommended products.

## 4. Testing

Both recommendation strategies were tested using real Olist dataset records retrieved from Neo4j.

For one tested customer, both algorithms successfully generated five recommendations.

## 5. Comparison

| Strategy | Main idea |
|---|---|
| User-Based | Find similar customers |
| Item-Based | Find similar products |

Both strategies use Jaccard similarity but compare different sets.
