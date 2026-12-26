# PROJECT REPORT
# E-Commerce Knowledge Graph & Recommendation System

**Technology:** Neo4j, Cypher, Python  
**Database:** Neo4j 5 Community Edition  
**Project Type:** Graph Database and Data Analytics  
**Repository:** https://github.com/nausheenali02/Neo4j_Graph_Database_Demo

---

## 1. Introduction

The E-Commerce Knowledge Graph and Recommendation System is a graph database project developed using Neo4j, Cypher and Python.

The project demonstrates how interconnected e-commerce information can be represented through graph structures and analysed to discover meaningful relationships between customers, products, orders, categories and reviews.

Unlike traditional relational data representations, graph databases focus on entities and their relationships, making relationship-based queries and graph traversal more intuitive.

## 2. Problem Statement

E-commerce platforms generate interconnected information involving customer purchases, product categories, orders and reviews.

Understanding these relationships is important for customer behaviour analysis, product association discovery and recommendation systems.

This project addresses the problem by implementing a graph-based data model that enables efficient relationship exploration and analytical querying.

## 3. Project Objectives

- Understand and implement graph database concepts.
- Create nodes and relationships using Neo4j.
- Perform graph operations using Cypher.
- Generate synthetic e-commerce datasets using Python.
- Integrate Python with Neo4j.
- Analyse customer purchasing behaviour.
- Identify frequently purchased product combinations.
- Generate structured analytical reports.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Neo4j 5 Community | Graph database |
| Cypher | Graph query language |
| Python | Data generation and integration |
| Pandas | Dataset processing |
| Neo4j Python Driver | Database connectivity |
| python-dotenv | Environment configuration |
| Docker | Database containerization |
| CSV | Dataset and report storage |

## 5. System Architecture

The project follows a Python-to-Neo4j data processing architecture.

1. Python generates synthetic e-commerce datasets.
2. Pandas exports the datasets into CSV files.
3. The Neo4j Python Driver connects Python to the database.
4. Cypher queries create nodes and relationships.
5. Analytical Cypher queries extract business insights.
6. Python executes analytical queries and exports results into CSV reports.

### Architecture Flow

```text
Synthetic Data Generation
          |
          v
     Python + Pandas
          |
          v
       CSV Files
          |
          v
  Neo4j Python Driver
          |
          v
     Neo4j Database
          |
          v
     Cypher Queries
          |
          v
   Graph Analytics
          |
          v
     Python Reports
          |
          v
       CSV Output
```

## 6. Graph Database Design

The database consists of five node labels.

### 6.1 Nodes

| Node | Properties |
|---|---|
| Customer | customer_id, name, email, city, age |
| Product | product_id, name, price |
| Category | category_id, name |
| Order | order_id, order_date, status |
| Review | review_id, rating, comment |

### 6.2 Relationships

| Relationship | Direction | Description |
|---|---|---|
| PLACED | Customer → Order | Customer places an order |
| CONTAINS | Order → Product | Order contains products |
| BELONGS_TO | Product → Category | Product belongs to a category |
| WROTE | Customer → Review | Customer writes a review |
| REVIEWS | Review → Product | Review refers to a product |

Unique constraints were implemented for all five node types to maintain entity identity and prevent duplicate identifiers.

## 7. Dataset Description

Synthetic datasets were generated using Python with a fixed random seed for reproducibility.

| Dataset | Records |
|---|---:|
| Customers | 100 |
| Categories | 8 |
| Products | 30 |
| Orders | 200 |
| Order Items | 413 |
| Reviews | 100 |
| **Total** | **851** |

The datasets were stored in CSV format and imported into Neo4j through Python.

## 8. Database Implementation

The Neo4j database was deployed using Docker Compose.

The database exposed:

- Port 7474 for Neo4j Browser.
- Port 7687 for Bolt protocol connectivity.

The Python integration implemented:

- Database connectivity verification.
- CSV loading using Pandas.
- Parameterized Cypher queries.
- MERGE operations for node creation.
- Relationship creation.
- Transaction-based database writes.

## 9. Cypher Analytics Implementation

Five major analytical operations were implemented.

### 9.1 Top-Selling Products

Identifies products with the highest total ordered quantities.

**Business application:** Identifying popular products and supporting inventory decisions.

### 9.2 Most Active Customers

Identifies customers who have placed the highest number of orders.

**Business application:** Customer engagement and loyalty analysis.

### 9.3 Average Product Ratings

Calculates average product ratings based on customer reviews.

**Business application:** Understanding product satisfaction and customer feedback.

### 9.4 Customer Purchase History

Retrieves order history and associated products for an individual customer.

**Business application:** Customer profiling and personalized recommendations.

### 9.5 Frequently Purchased Together

Identifies product pairs appearing in the same orders.

**Business application:** Product bundling, cross-selling and recommendation strategies.

## 10. Python Analytics Integration

The Neo4j Python Driver was used to execute analytical Cypher queries programmatically.

The results were processed using Pandas and exported into five CSV reports:

1. average_product_ratings.csv
2. customer_purchase_history.csv
3. frequently_purchased_together.csv
4. most_active_customers.csv
5. top_selling_products.csv

This automated reporting process connects graph database analysis with Python-based data processing.

## 11. Results and Observations

The final database contains:

| Metric | Result |
|---|---:|
| Total nodes | 438 |
| Total relationships | 843 |
| Node labels | 5 |
| Relationship types | 5 |
| Unique constraints | 5 |
| Analytical reports | 5 |

All five relationship types were verified successfully.

The top-selling products report identified:

| Product | Quantity Sold | Number of Orders |
|---|---:|---:|
| Headphones | 44 | 19 |
| Face Cream | 42 | 20 |
| Jacket | 42 | 18 |
| Coffee Maker | 39 | 17 |

The Python analytics script successfully generated all five analytical CSV reports.

## 12. Challenges and Solutions

| Challenge | Solution |
|---|---|
| Setting up Neo4j locally | Used Docker Compose |
| Maintaining unique entities | Implemented unique constraints |
| Importing multiple CSV datasets | Used Python and Pandas |
| Creating graph relationships | Used Cypher MERGE operations |
| Connecting Python to Neo4j | Configured the Neo4j Python Driver |
| Automating analytical reports | Implemented Python-based query execution and CSV export |

## 13. Business Applications

The project demonstrates concepts applicable to:

- E-commerce recommendation engines.
- Customer purchase behaviour analysis.
- Product association analysis.
- Cross-selling and product bundling.
- Customer relationship analysis.
- Graph-based information exploration.

## 14. Future Enhancements

Potential improvements include:

- Integration with Neo4j Graph Data Science.
- Collaborative filtering and graph-based recommendations.
- Interactive Streamlit dashboard.
- Customer similarity analysis.
- GraphRAG-based natural language querying.
- Real-time e-commerce data integration.

## 15. Conclusion

The project successfully demonstrates the implementation of a graph database using Neo4j, Cypher and Python.

It covers the complete workflow from synthetic data generation and database design to graph creation, relationship analysis and automated report generation.

The implementation provides practical experience with graph database architecture, Cypher querying, Python database integration and relationship-based analytics.

---

**Project:** E-Commerce Knowledge Graph & Recommendation System  
**Repository:** https://github.com/nausheenali02/Neo4j_Graph_Database_Demo  
**Technologies:** Neo4j, Cypher, Python, Pandas and Docker