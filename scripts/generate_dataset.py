
import pandas as pd
import random
import os
from datetime import datetime, timedelta

random.seed(42)

# Project data directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

# 1. Customers
first_names = ["Aarav", "Aditi", "Rahul", "Priya", "Rohan",
               "Ananya", "Kabir", "Sneha", "Arjun", "Meera"]

last_names = ["Sharma", "Verma", "Singh", "Gupta", "Khan"]

customers = []

for i in range(1, 101):
    customers.append({
        "customer_id": f"CUST{i:03d}",
        "name": f"{random.choice(first_names)} {random.choice(last_names)}",
        "email": f"customer{i}@example.com",
        "city": random.choice(["Delhi", "Mumbai", "Bangalore",
                               "Pune", "Hyderabad", "Noida"]),
        "age": random.randint(18, 60)
    })

# 2. Categories
categories = [
    {"category_id": "CAT01", "name": "Electronics"},
    {"category_id": "CAT02", "name": "Fashion"},
    {"category_id": "CAT03", "name": "Books"},
    {"category_id": "CAT04", "name": "Home & Kitchen"},
    {"category_id": "CAT05", "name": "Beauty"},
    {"category_id": "CAT06", "name": "Sports"},
    {"category_id": "CAT07", "name": "Accessories"},
    {"category_id": "CAT08", "name": "Gaming"}
]

# 3. Products
product_names = [
    "Laptop", "Smartphone", "Headphones", "Smartwatch",
    "T-Shirt", "Jeans", "Sneakers", "Jacket",
    "Python Programming", "Data Science Handbook",
    "Cookbook", "Novel", "Coffee Maker", "Blender",
    "Desk Lamp", "Bedsheet", "Face Cream", "Perfume",
    "Sunscreen", "Hair Serum", "Football", "Yoga Mat",
    "Dumbbells", "Running Shoes", "Backpack", "Wallet",
    "Sunglasses", "Gaming Mouse", "Keyboard", "Game Controller"
]

products = []

for i, name in enumerate(product_names, 1):
    category = categories[(i - 1) % len(categories)]

    products.append({
        "product_id": f"PROD{i:03d}",
        "name": name,
        "price": random.randint(299, 75000),
        "category_id": category["category_id"]
    })

# 4. Orders and order items
orders = []
order_items = []

start_date = datetime(2026, 1, 1)

for i in range(1, 201):
    order_id = f"ORD{i:03d}"
    customer = random.choice(customers)
    order_date = start_date + timedelta(days=random.randint(0, 350))

    orders.append({
        "order_id": order_id,
        "customer_id": customer["customer_id"],
        "order_date": order_date.strftime("%Y-%m-%d"),
        "status": random.choice(
            ["Delivered", "Shipped", "Processing", "Cancelled"]
        )
    })

    selected_products = random.sample(products, random.randint(1, 3))

    for product in selected_products:
        order_items.append({
            "order_id": order_id,
            "product_id": product["product_id"],
            "quantity": random.randint(1, 3)
        })

# 5. Reviews
reviews = []

for i in range(1, 101):
    customer = random.choice(customers)
    product = random.choice(products)

    reviews.append({
        "review_id": f"REV{i:03d}",
        "customer_id": customer["customer_id"],
        "product_id": product["product_id"],
        "rating": random.randint(1, 5),
        "comment": random.choice([
            "Excellent product!",
            "Good quality.",
            "Value for money.",
            "Average experience.",
            "Not satisfied."
        ])
    })

# Export datasets
datasets = {
    "customers.csv": customers,
    "categories.csv": categories,
    "products.csv": products,
    "orders.csv": orders,
    "order_items.csv": order_items,
    "reviews.csv": reviews
}

for filename, records in datasets.items():
    filepath = os.path.join(DATA_DIR, filename)
    pd.DataFrame(records).to_csv(filepath, index=False)
    print(f"Created {filename}: {len(records)} records")

print("\nAll datasets generated successfully!")
