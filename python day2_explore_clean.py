# ============================================
# Day 2: Load, Explore & Clean Customer Data
# Store Customer Data Management Project
# ============================================

import pandas as pd

# ============================================
# Step 1: Load the CSV file
# ============================================

df = pd.read_csv("customers.csv")
print("✅ Data loaded successfully!\n")

# ============================================
# Step 2: Explore the data
# ============================================

print("=" * 45)
print("BASIC INFO")
print("=" * 45)

print(f"\nTotal customers: {len(df)}")
print(f"Total columns : {len(df.columns)}")

print("\n--- First 5 rows ---")
print(df.head())

print("\n--- Column data types ---")
print(df.dtypes)

print("\n--- Summary statistics ---")
print(df.describe())

# ============================================
# Step 3: Find missing values
# ============================================

print("\n" + "=" * 45)
print("MISSING VALUES CHECK")
print("=" * 45)

missing = df.isnull().sum()
print(missing[missing > 0] if missing.sum() > 0 else "✅ No missing values found!")

# ============================================
# Step 4: Find duplicate rows
# ============================================

print("\n" + "=" * 45)
print("DUPLICATE ROWS CHECK")
print("=" * 45)

duplicates = df.duplicated().sum()
print(f"Duplicate rows found: {duplicates}")

if duplicates > 0:
    df = df.drop_duplicates()
    print(f"✅ Duplicates removed. Rows remaining: {len(df)}")

# ============================================
# Step 5: Fix data types
# ============================================

print("\n" + "=" * 45)
print("FIXING DATA TYPES")
print("=" * 45)

# Convert join_date to proper date format
df["join_date"] = pd.to_datetime(df["join_date"])
print("✅ join_date converted to datetime")

# Convert is_active to boolean (in case it loaded as string)
df["is_active"] = df["is_active"].astype(bool)
print("✅ is_active confirmed as boolean")

# ============================================
# Step 6: Add a useful new column
# ============================================

print("\n" + "=" * 45)
print("ADDING NEW COLUMNS")
print("=" * 45)

# Average spend per purchase
df["avg_spend_per_purchase"] = (
    df["total_spent"] / df["total_purchases"]
).round(2)
print("✅ avg_spend_per_purchase column added")

# Customer tier based on total spent
def assign_tier(spent):
    if spent >= 30000:
        return "Gold"
    elif spent >= 15000:
        return "Silver"
    else:
        return "Bronze"

df["customer_tier"] = df["total_spent"].apply(assign_tier)
print("✅ customer_tier column added (Bronze / Silver / Gold)")

# ============================================
# Step 7: Quick insights preview
# ============================================

print("\n" + "=" * 45)
print("QUICK INSIGHTS")
print("=" * 45)

print(f"\nActive customers  : {df['is_active'].sum()}")
print(f"Inactive customers: {(~df['is_active']).sum()}")

print("\nCustomers per tier:")
print(df["customer_tier"].value_counts())

print("\nTop 5 cities by customer count:")
print(df["city"].value_counts().head())

print("\nAverage age:", round(df["age"].mean(), 1))
print("Average total spent: ₹", round(df["total_spent"].mean(), 2))

# ============================================
# Step 8: Save cleaned data
# ============================================

df.to_csv("customers_cleaned.csv", index=False)
print("\n✅ Cleaned data saved as customers_cleaned.csv")
print("You're ready for Day 3!")