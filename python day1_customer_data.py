# ============================================
# Day 1: Setup & Generate Sample Customer Data
# Store Customer Data Management Project
# ============================================

# Step 1: Install required libraries (run this in terminal first)
# pip install pandas faker

import pandas as pd
from faker import Faker
import random

# Initialize Faker
fake = Faker()
random.seed(42)  # So you get the same data every time you run it

# ============================================
# Step 2: Define store categories & products
# ============================================

CATEGORIES = ["Electronics", "Clothing", "Groceries", "Home & Kitchen", "Sports"]

CITIES = ["Mumbai", "Delhi", "Pune", "Bangalore", "Chennai",
          "Hyderabad", "Kolkata", "Ahmedabad", "Jaipur", "Nagpur"]

# ============================================
# Step 3: Generate 200 fake customers
# ============================================

def generate_customers(num_customers=200):
    customers = []

    for i in range(1, num_customers + 1):
        customer = {
            "customer_id": f"CUST{i:04d}",          # e.g. CUST0001
            "name": fake.name(),
            "email": fake.email(),
            "phone": fake.phone_number(),
            "age": random.randint(18, 65),
            "gender": random.choice(["Male", "Female", "Other"]),
            "city": random.choice(CITIES),
            "join_date": fake.date_between(start_date="-3y", end_date="today"),
            "total_purchases": random.randint(1, 50),
            "total_spent": round(random.uniform(500, 50000), 2),  # in rupees
            "preferred_category": random.choice(CATEGORIES),
            "loyalty_points": random.randint(0, 5000),
            "is_active": random.choice([True, True, True, False]),  # 75% active
        }
        customers.append(customer)

    return customers

# ============================================
# Step 4: Create DataFrame and save to CSV
# ============================================

print("Generating customer data...")
data = generate_customers(200)

df = pd.DataFrame(data)

# Preview the data
print("\n--- First 5 customers ---")
print(df.head())

print("\n--- Data shape ---")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

print("\n--- Column names ---")
print(df.columns.tolist())

print("\n--- Data types ---")
print(df.dtypes)

# Save to CSV
df.to_csv("customers.csv", index=False)
print("\n✅ customers.csv saved successfully!")
print("You're ready for Day 2!")