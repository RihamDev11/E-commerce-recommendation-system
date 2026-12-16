
// 1. Display all customers
MATCH (c:Customer)
RETURN c
LIMIT 20;


// 2. Display all products
MATCH (p:Product)
RETURN p
LIMIT 20;


// 3. Find products purchased by a customer
// Replace the parameter when executing the query
MATCH (c:Customer)-[:PLACED]->(:Order)-[:CONTAINS]->(p:Product)
WHERE c.customer_unique_id = $customer_id
RETURN p.product_id AS product_id,
       p.category AS category;


// 4. Count orders per customer
MATCH (c:Customer)-[:PLACED]->(o:Order)
RETURN c.customer_unique_id AS customer,
       count(o) AS total_orders
ORDER BY total_orders DESC
LIMIT 20;


// 5. Find the most popular products
MATCH (:Customer)-[:PLACED]->(:Order)-[:CONTAINS]->(p:Product)
RETURN p.product_id AS product_id,
       p.category AS category,
       count(*) AS purchases
ORDER BY purchases DESC
LIMIT 20;


// 6. Find customers who bought the same product
MATCH (c1:Customer)-[:PLACED]->(:Order)-[:CONTAINS]->(p:Product)
      <-[:CONTAINS]-(:Order)<-[:PLACED]-(c2:Customer)
WHERE c1 <> c2
RETURN DISTINCT
       c1.customer_unique_id AS customer1,
       c2.customer_unique_id AS customer2,
       p.product_id AS shared_product
LIMIT 50;


// 7. Find customers and their orders using OPTIONAL MATCH
MATCH (c:Customer)
OPTIONAL MATCH (c)-[:PLACED]->(o:Order)
RETURN c.customer_unique_id AS customer,
       collect(o.order_id) AS orders
LIMIT 20;


// 8. Use UNWIND to process a list
UNWIND ["Laptop", "Mouse", "Keyboard"] AS product
RETURN product;


// 9. Calculate the number of distinct products purchased per customer
MATCH (c:Customer)-[:PLACED]->(:Order)-[:CONTAINS]->(p:Product)
WITH c, count(DISTINCT p) AS total_products
RETURN c.customer_unique_id AS customer,
       total_products
ORDER BY total_products DESC
LIMIT 20;


// 10. Find variable-length paths between customers and products
MATCH path = (c:Customer)-[:PLACED|CONTAINS*1..2]->(p:Product)
RETURN path
LIMIT 20;
