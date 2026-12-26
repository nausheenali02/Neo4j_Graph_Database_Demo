
import os
import pandas as pd

from dotenv import load_dotenv
from neo4j import GraphDatabase

# Project paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORT_DIR = os.path.join(BASE_DIR, "reports")
os.makedirs(REPORT_DIR, exist_ok=True)

# Load environment variables
load_dotenv(os.path.join(BASE_DIR, ".env"))

URI = os.getenv("NEO4J_URI")
USERNAME = os.getenv("NEO4J_USERNAME")
PASSWORD = os.getenv("NEO4J_PASSWORD")
DATABASE = os.getenv("NEO4J_DATABASE", "neo4j")


# Analytical Cypher queries
QUERIES = {
    "top_selling_products": """
        MATCH (o:Order)-[r:CONTAINS]->(p:Product)
        RETURN p.name AS Product,
               sum(r.quantity) AS TotalQuantitySold,
               count(DISTINCT o) AS NumberOfOrders
        ORDER BY TotalQuantitySold DESC
        LIMIT 10
    """,

    "most_active_customers": """
        MATCH (c:Customer)-[:PLACED]->(o:Order)
        RETURN c.name AS Customer,
               c.city AS City,
               count(o) AS TotalOrders
        ORDER BY TotalOrders DESC
        LIMIT 10
    """,

    "average_product_ratings": """
        MATCH (:Customer)-[:WROTE]->(r:Review)-[:REVIEWS]->(p:Product)
        RETURN p.name AS Product,
               round(avg(r.rating), 2) AS AverageRating,
               count(r) AS TotalReviews
        ORDER BY AverageRating DESC
    """,

    "customer_purchase_history": """
        MATCH (c:Customer {customer_id: 'CUST001'})
              -[:PLACED]->(o:Order)
              -[r:CONTAINS]->(p:Product)
        RETURN c.name AS Customer,
               o.order_id AS OrderID,
               o.order_date AS OrderDate,
               p.name AS Product,
               r.quantity AS Quantity,
               o.status AS OrderStatus
        ORDER BY o.order_date DESC
    """,

    "frequently_purchased_together": """
        MATCH (p1:Product)<-[:CONTAINS]-(o:Order)
              -[:CONTAINS]->(p2:Product)
        WHERE p1.product_id < p2.product_id
        RETURN p1.name AS Product1,
               p2.name AS Product2,
               count(DISTINCT o) AS SharedOrders
        ORDER BY SharedOrders DESC
        LIMIT 10
    """
}


def run_analytics():

    driver = GraphDatabase.driver(
        URI,
        auth=(USERNAME, PASSWORD)
    )

    try:
        driver.verify_connectivity()
        print("Connected to Neo4j successfully!\n")

        with driver.session(database=DATABASE) as session:

            for report_name, query in QUERIES.items():

                print(f"\nRunning: {report_name}")

                result = session.run(query)
                records = [record.data() for record in result]

                df = pd.DataFrame(records)

                output_file = os.path.join(
                    REPORT_DIR,
                    f"{report_name}.csv"
                )

                df.to_csv(output_file, index=False)

                print(df.to_string(index=False))
                print(f"\nExported: {output_file}")

        print("\nAll analytical reports generated successfully!")

    finally:
        driver.close()


if __name__ == "__main__":
    run_analytics()
