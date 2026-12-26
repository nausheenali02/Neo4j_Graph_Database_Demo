
/*
PROJECT: E-Commerce Knowledge Graph
DATABASE: Neo4j
PURPOSE: E-commerce Graph Analytics
*/

/* 1. TOP-SELLING PRODUCTS */

MATCH (o:Order)-[r:CONTAINS]->(p:Product)
RETURN
    p.name AS Product,
    sum(r.quantity) AS TotalQuantitySold,
    count(DISTINCT o) AS NumberOfOrders
ORDER BY TotalQuantitySold DESC
LIMIT 10;


/* 2. MOST ACTIVE CUSTOMERS */

MATCH (c:Customer)-[:PLACED]->(o:Order)
RETURN
    c.name AS Customer,
    c.city AS City,
    count(o) AS TotalOrders
ORDER BY TotalOrders DESC
LIMIT 10;


/* 3. AVERAGE PRODUCT RATINGS */

MATCH (:Customer)-[:WROTE]->(r:Review)-[:REVIEWS]->(p:Product)
RETURN
    p.name AS Product,
    round(avg(r.rating), 2) AS AverageRating,
    count(r) AS TotalReviews
ORDER BY AverageRating DESC;


/* 4. CUSTOMER PURCHASE HISTORY */

MATCH (c:Customer {customer_id: "CUST001"})
      -[:PLACED]->(o:Order)
      -[r:CONTAINS]->(p:Product)
RETURN
    c.name AS Customer,
    o.order_id AS OrderID,
    o.order_date AS OrderDate,
    p.name AS Product,
    r.quantity AS Quantity,
    o.status AS OrderStatus
ORDER BY o.order_date DESC;


/* 5. FREQUENTLY PURCHASED TOGETHER */

MATCH (p1:Product)<-[:CONTAINS]-(o:Order)
      -[:CONTAINS]->(p2:Product)
WHERE p1.product_id < p2.product_id
RETURN
    p1.name AS Product1,
    p2.name AS Product2,
    count(DISTINCT o) AS SharedOrders
ORDER BY SharedOrders DESC
LIMIT 10;
