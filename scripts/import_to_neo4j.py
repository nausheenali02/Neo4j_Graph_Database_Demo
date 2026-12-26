
import os
import pandas as pd

from dotenv import load_dotenv
from neo4j import GraphDatabase

# Load environment variables
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

load_dotenv(os.path.join(BASE_DIR, ".env"))

URI = os.getenv("NEO4J_URI")
USERNAME = os.getenv("NEO4J_USERNAME")
PASSWORD = os.getenv("NEO4J_PASSWORD")
DATABASE = os.getenv("NEO4J_DATABASE", "neo4j")


def load_csv(filename):
    path = os.path.join(DATA_DIR, filename)
    return pd.read_csv(path).to_dict(orient="records")


def import_data(tx, query, rows):
    if not rows:
        return

    tx.run(query, rows=rows).consume()


def main():

    driver = GraphDatabase.driver(
        URI,
        auth=(USERNAME, PASSWORD)
    )

    driver.verify_connectivity()
    print("Connected to Neo4j successfully!")

    with driver.session(database=DATABASE) as session:

        # 1. Import customers
        customers = load_csv("customers.csv")

        session.execute_write(
            import_data,
            """
            UNWIND $rows AS row
            MERGE (c:Customer {customer_id: row.customer_id})
            SET c.name = row.name,
                c.email = row.email,
                c.city = row.city,
                c.age = row.age
            """,
            customers
        )
        print(f"Imported {len(customers)} customers")

        # 2. Import categories
        categories = load_csv("categories.csv")

        session.execute_write(
            import_data,
            """
            UNWIND $rows AS row
            MERGE (c:Category {category_id: row.category_id})
            SET c.name = row.name
            """,
            categories
        )
        print(f"Imported {len(categories)} categories")

        # 3. Import products and category relationships
        products = load_csv("products.csv")

        session.execute_write(
            import_data,
            """
            UNWIND $rows AS row
            MERGE (p:Product {product_id: row.product_id})
            SET p.name = row.name,
                p.price = row.price

            WITH p, row
            MATCH (c:Category {category_id: row.category_id})
            MERGE (p)-[:BELONGS_TO]->(c)
            """,
            products
        )
        print(f"Imported {len(products)} products")

        # 4. Import orders and customer relationships
        orders = load_csv("orders.csv")

        session.execute_write(
            import_data,
            """
            UNWIND $rows AS row
            MERGE (o:Order {order_id: row.order_id})
            SET o.order_date = row.order_date,
                o.status = row.status

            WITH o, row
            MATCH (c:Customer {customer_id: row.customer_id})
            MERGE (c)-[:PLACED]->(o)
            """,
            orders
        )
        print(f"Imported {len(orders)} orders")

        # 5. Import order items and product relationships
        order_items = load_csv("order_items.csv")

        session.execute_write(
            import_data,
            """
            UNWIND $rows AS row
            MATCH (o:Order {order_id: row.order_id})
            MATCH (p:Product {product_id: row.product_id})
            MERGE (o)-[r:CONTAINS]->(p)
            SET r.quantity = row.quantity
            """,
            order_items
        )
        print(f"Imported {len(order_items)} order items")

        # 6. Import reviews and relationships
        reviews = load_csv("reviews.csv")

        session.execute_write(
            import_data,
            """
            UNWIND $rows AS row
            MERGE (r:Review {review_id: row.review_id})
            SET r.rating = row.rating,
                r.comment = row.comment

            WITH r, row
            MATCH (c:Customer {customer_id: row.customer_id})
            MATCH (p:Product {product_id: row.product_id})
            MERGE (c)-[:WROTE]->(r)
            MERGE (r)-[:REVIEWS]->(p)
            """,
            reviews
        )
        print(f"Imported {len(reviews)} reviews")

    driver.close()

    print("\nAll datasets imported successfully!")


if __name__ == "__main__":
    main()
