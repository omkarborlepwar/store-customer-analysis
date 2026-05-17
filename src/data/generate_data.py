import pandas as pd
from faker import Faker
import random
from pathlib import Path


DATA_DIR = Path(__file__).resolve().parents[2] / "data" / "raw"

CATEGORIES = ["Electronics", "Clothing", "Groceries", "Home & Kitchen", "Sports"]

CITIES = [
    "Mumbai", "Delhi", "Pune", "Bangalore", "Chennai",
    "Hyderabad", "Kolkata", "Ahmedabad", "Jaipur", "Nagpur",
]


def generate_customers(num_customers: int = 200) -> pd.DataFrame:
    fake = Faker()
    random.seed(42)

    customers = []
    for i in range(1, num_customers + 1):
        customer = {
            "customer_id": f"CUST{i:04d}",
            "name": fake.name(),
            "email": fake.email(),
            "phone": fake.phone_number(),
            "age": random.randint(18, 65),
            "gender": random.choice(["Male", "Female", "Other"]),
            "city": random.choice(CITIES),
            "join_date": fake.date_between(start_date="-3y", end_date="today"),
            "total_purchases": random.randint(1, 50),
            "total_spent": round(random.uniform(500, 50000), 2),
            "preferred_category": random.choice(CATEGORIES),
            "loyalty_points": random.randint(0, 5000),
            "is_active": random.choice([True, True, True, False]),
        }
        customers.append(customer)

    return pd.DataFrame(customers)


if __name__ == "__main__":
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    df = generate_customers()
    output_path = DATA_DIR / "customers.csv"
    df.to_csv(output_path, index=False)
    print(f"Generated {len(df)} customers -> {output_path}")
    print(f"Shape: {df.shape}")
