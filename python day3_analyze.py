# ============================================
# Day 3: Analyze Customer Behavior
# Store Customer Data Management Project
# ============================================

import pandas as pd

# ============================================
# Step 1: Load cleaned data
# ============================================

df = pd.read_csv("customers_cleaned.csv", parse_dates=["join_date"])
print("✅ Cleaned data loaded!\n")

# ============================================
# Step 2: Group customers by city
# ============================================

print("=" * 45)
print("SALES BY CITY")
print("=" * 45)

city_stats = df.groupby("city").agg(
    total_customers=("customer_id", "count"),
    total_revenue=("total_spent", "sum"),
    avg_spent=("total_spent", "mean"),
    avg_purchases=("total_purchases", "mean")
).round(2).sort_values("total_revenue", ascending=False)

print(city_stats)

# ============================================
# Step 3: Group customers by age range
# ============================================

print("\n" + "=" * 45)
print("CUSTOMERS BY AGE GROUP")
print("=" * 45)

bins = [18, 25, 35, 45, 55, 65]
labels = ["18-25", "26-35", "36-45", "46-55", "56-65"]
df["age_group"] = pd.cut(df["age"], bins=bins, labels=labels, right=True)

age_stats = df.groupby("age_group", observed=True).agg(
    total_customers=("customer_id", "count"),
    avg_spent=("total_spent", "mean"),
    avg_loyalty_points=("loyalty_points", "mean")
).round(2)

print(age_stats)

# ============================================
# Step 4: Top 10 customers by total spent
# ============================================

print("\n" + "=" * 45)
print("TOP 10 CUSTOMERS BY TOTAL SPENT")
print("=" * 45)

top10 = df[["customer_id", "name", "city", "total_spent",
            "total_purchases", "customer_tier"]]\
        .sort_values("total_spent", ascending=False)\
        .head(10)\
        .reset_index(drop=True)

top10.index += 1  # Start ranking from 1
print(top10.to_string())

# ============================================
# Step 5: Sales by preferred category
# ============================================

print("\n" + "=" * 45)
print("REVENUE BY PRODUCT CATEGORY")
print("=" * 45)

category_stats = df.groupby("preferred_category").agg(
    total_customers=("customer_id", "count"),
    total_revenue=("total_spent", "sum"),
    avg_spent=("total_spent", "mean")
).round(2).sort_values("total_revenue", ascending=False)

print(category_stats)

# ============================================
# Step 6: Monthly joining trend
# ============================================

print("\n" + "=" * 45)
print("CUSTOMER JOINING TREND (by month)")
print("=" * 45)

df["join_month"] = df["join_date"].dt.to_period("M")
monthly_joins = df.groupby("join_month")["customer_id"].count()
monthly_joins.name = "new_customers"
print(monthly_joins.tail(12))  # Last 12 months

# ============================================
# Step 7: Average order value per tier
# ============================================

print("\n" + "=" * 45)
print("AVERAGE SPEND PER CUSTOMER TIER")
print("=" * 45)

tier_stats = df.groupby("customer_tier").agg(
    total_customers=("customer_id", "count"),
    avg_spent=("total_spent", "mean"),
    avg_purchases=("total_purchases", "mean"),
    avg_loyalty_points=("loyalty_points", "mean")
).round(2)

print(tier_stats)

# ============================================
# Step 8: Gender breakdown
# ============================================

print("\n" + "=" * 45)
print("GENDER BREAKDOWN")
print("=" * 45)

gender_stats = df.groupby("gender").agg(
    count=("customer_id", "count"),
    avg_spent=("total_spent", "mean")
).round(2)

print(gender_stats)

# ============================================
# Step 9: Save analysis results
# ============================================

city_stats.to_csv("analysis_city.csv")
category_stats.to_csv("analysis_category.csv")
top10.to_csv("analysis_top10_customers.csv")

print("\n✅ Analysis files saved:")
print("   - analysis_city.csv")
print("   - analysis_category.csv")
print("   - analysis_top10_customers.csv")
print("\nYou're ready for Day 4!")