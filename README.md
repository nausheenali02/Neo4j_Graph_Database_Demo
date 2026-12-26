# E-Commerce Knowledge Graph & Recommendation System

A graph database project developed using **Neo4j, Cypher and Python** to model e-commerce relationships, analyse customer purchasing behaviour and identify product associations.

## Project Overview

This project demonstrates how graph databases can represent and analyse interconnected e-commerce data using nodes and relationships.

The system models customers, products, categories, orders and reviews in Neo4j and performs analytical queries using Cypher. Python is integrated to generate datasets, import records and export analytical results.

## Technology Stack

- **Database:** Neo4j 5 Community Edition
- **Query Language:** Cypher
- **Programming Language:** Python
- **Libraries:** Pandas, Neo4j Python Driver, python-dotenv
- **Containerization:** Docker and Docker Compose
- **Data Format:** CSV

## Project Architecture

```text
Python Dataset Generator
          |
          v
     CSV Datasets
          |
          v
 Python Neo4j Driver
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
    CSV Reports
```

## Database Schema

### Nodes

| Node | Description |
|---|---|
| Customer | Customer information |
| Product | Product information |
| Category | Product categories |
| Order | Customer orders |
| Review | Product reviews |

### Relationships

| Relationship | Description |
|---|---|
| PLACED | Customer places an order |
| CONTAINS | Order contains a product |
| BELONGS_TO | Product belongs to a category |
| WROTE | Customer writes a review |
| REVIEWS | Review refers to a product |

## Dataset Statistics

| Dataset | Records |
|---|---:|
| Customers | 100 |
| Categories | 8 |
| Products | 30 |
| Orders | 200 |
| Order Items | 413 |
| Reviews | 100 |

**Total:** 851 source records.

### Graph Statistics

- Total Nodes: 438
- Total Relationships: 843
- Unique Node Labels: 5
- Relationship Types: 5

## Project Features

1. Synthetic e-commerce dataset generation using Python.
2. Graph database creation using Neo4j.
3. Unique constraints for database integrity.
4. Automated CSV data import through Python.
5. Graph relationship modelling.
6. Interactive graph visualization.
7. Customer purchase history analysis.
8. Top-selling product analysis.
9. Product rating analysis.
10. Frequently purchased together analysis.
11. Automated analytical report generation.

## Analytical Queries

The project implements five major analytical operations:

- Top-selling products.
- Most active customers.
- Average product ratings.
- Customer purchase history.
- Frequently purchased together.

## Project Structure

```text
Neo4j_Graph_Database_Demo/
│
├── data/
├── scripts/
│   ├── generate_dataset.py
│   ├── import_to_neo4j.py
│   └── run_analytics.py
│
├── queries/
│   └── analytics_queries.cypher
│
├── reports/
│   ├── average_product_ratings.csv
│   ├── customer_purchase_history.csv
│   ├── frequently_purchased_together.csv
│   ├── most_active_customers.csv
│   └── top_selling_products.csv
│
├── screenshots/
│
├── docker-compose.yml
├── .env
├── .gitignore
└── README.md
```

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/nausheenali02/Neo4j_Graph_Database_Demo.git
cd Neo4j_Graph_Database_Demo
```

### 2. Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
pip install pandas neo4j python-dotenv
```

### 3. Configure environment variables

Create a `.env` file containing:

```env
NEO4J_URI=bolt://localhost:7687
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=YOUR_NEO4J_PASSWORD
NEO4J_DATABASE=neo4j
```

### 4. Start Neo4j

```bash
docker compose up -d
```

Open Neo4j Browser:

http://localhost:7474

### 5. Generate datasets

```bash
python scripts/generate_dataset.py
```

### 6. Import datasets

```bash
python scripts/import_to_neo4j.py
```

### 7. Run analytics

```bash
python scripts/run_analytics.py
```

Generated analytical reports are saved in the `reports/` directory.

## Business Applications

- Product recommendation systems.
- Customer behaviour analysis.
- Cross-selling and product bundling.
- Product performance analysis.
- Customer purchase pattern discovery.
- Relationship-based data exploration.

## Future Enhancements

- Build a recommendation engine using graph algorithms.
- Integrate Graph Data Science algorithms.
- Develop an interactive Streamlit dashboard.
- Implement advanced customer similarity analysis.
- Explore GraphRAG for natural-language graph querying.

## Conclusion

This project demonstrates the practical implementation of graph database technology in e-commerce analytics. By combining Neo4j, Cypher and Python, it provides a structured approach to modelling interconnected data and extracting meaningful business insights.

**Project:** E-Commerce Knowledge Graph & Recommendation System  
**Database:** Neo4j 5 Community Edition  
**Language:** Python