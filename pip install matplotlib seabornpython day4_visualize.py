# ============================================
# Day 4: Visualize Insights with Charts
# Store Customer Data Management Project
# ============================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns

# Install if needed:
# pip install matplotlib seaborn

# Global style
sns.set_theme(style="whitegrid")
plt.rcParams["figure.dpi"] = 120
plt.rcParams["font.size"] = 11

# ============================================
# Step 1: Load cleaned data
# ============================================

df = pd.read_csv("customers_cleaned.csv", parse_dates=["join_date"])
print("✅ Data loaded!\n")

# ============================================
# Chart 1: Total Revenue by City (Bar Chart)
# ============================================

city_revenue = df.groupby("city")["total_spent"].sum().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(10, 5))
bars = ax.bar(city_revenue.index, city_revenue.values,
              color=sns.color_palette("Blues_d", len(city_revenue)))
ax.set_title("Total Revenue by City", fontsize=14, fontweight="bold", pad=12)
ax.set_xlabel("City")
ax.set_ylabel("Total Revenue (₹)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x:,.0f}"))
plt.xticks(rotation=30, ha="right")

# Add value labels on bars
for bar in bars:
    ax.text(bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 200,
            f"₹{bar.get_height():,.0f}",
            ha="center", va="bottom", fontsize=9)

plt.tight_layout()
plt.savefig("chart1_revenue_by_city.png")
plt.show()
print("✅ Chart 1 saved: chart1_revenue_by_city.png")

# ============================================
# Chart 2: Customer Age Distribution (Pie Chart)
# ============================================

bins = [18, 25, 35, 45, 55, 65]
labels = ["18–25", "26–35", "36–45", "46–55", "56–65"]
df["age_group"] = pd.cut(df["age"], bins=bins, labels=labels, right=True)
age_counts = df["age_group"].value_counts().sort_index()

fig, ax = plt.subplots(figsize=(7, 7))
wedges, texts, autotexts = ax.pie(
    age_counts.values,
    labels=age_counts.index,
    autopct="%1.1f%%",
    startangle=140,
    colors=sns.color_palette("Set2", len(age_counts)),
    pctdistance=0.82
)
for at in autotexts:
    at.set_fontsize(10)
ax.set_title("Customer Age Distribution", fontsize=14, fontweight="bold", pad=16)

plt.tight_layout()
plt.savefig("chart2_age_distribution.png")
plt.show()
print("✅ Chart 2 saved: chart2_age_distribution.png")

# ============================================
# Chart 3: New Customers Over Time (Line Chart)
# ============================================

df["join_month"] = df["join_date"].dt.to_period("M")
monthly = df.groupby("join_month")["customer_id"].count()
monthly.index = monthly.index.astype(str)

fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(monthly.index, monthly.values,
        marker="o", linewidth=2, color="#1D9E75", markersize=5)
ax.fill_between(monthly.index, monthly.values, alpha=0.15, color="#1D9E75")
ax.set_title("New Customers Joining Per Month", fontsize=14, fontweight="bold", pad=12)
ax.set_xlabel("Month")
ax.set_ylabel("New Customers")
plt.xticks(rotation=45, ha="right", fontsize=9)
plt.tight_layout()
plt.savefig("chart3_monthly_joins.png")
plt.show()
print("✅ Chart 3 saved: chart3_monthly_joins.png")

# ============================================
# Chart 4: Revenue by Product Category (Horizontal Bar)
# ============================================

cat_revenue = df.groupby("preferred_category")["total_spent"]\
                .sum().sort_values()

fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.barh(cat_revenue.index, cat_revenue.values,
               color=sns.color_palette("Oranges_d", len(cat_revenue)))
ax.set_title("Revenue by Product Category", fontsize=14, fontweight="bold", pad=12)
ax.set_xlabel("Total Revenue (₹)")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x:,.0f}"))

for bar in bars:
    ax.text(bar.get_width() + 500,
            bar.get_y() + bar.get_height() / 2,
            f"₹{bar.get_width():,.0f}",
            va="center", fontsize=9)

plt.tight_layout()
plt.savefig("chart4_revenue_by_category.png")
plt.show()
print("✅ Chart 4 saved: chart4_revenue_by_category.png")

# ============================================
# Chart 5: Customer Tier Breakdown (Bar Chart)
# ============================================

tier_order = ["Bronze", "Silver", "Gold"]
tier_colors = {"Bronze": "#CD7F32", "Silver": "#A8A9AD", "Gold": "#FFD700"}
tier_counts = df["customer_tier"].value_counts().reindex(tier_order)

fig, ax = plt.subplots(figsize=(7, 5))
bars = ax.bar(tier_counts.index, tier_counts.values,
              color=[tier_colors[t] for t in tier_counts.index],
              edgecolor="white", linewidth=1.5)
ax.set_title("Customers by Loyalty Tier", fontsize=14, fontweight="bold", pad=12)
ax.set_xlabel("Tier")
ax.set_ylabel("Number of Customers")

for bar in bars:
    ax.text(bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 1,
            str(int(bar.get_height())),
            ha="center", va="bottom", fontsize=11, fontweight="bold")

plt.tight_layout()
plt.savefig("chart5_customer_tiers.png")
plt.show()
print("✅ Chart 5 saved: chart5_customer_tiers.png")

# ============================================
# Chart 6: Avg Spend by Gender (Bar Chart)
# ============================================

gender_avg = df.groupby("gender")["total_spent"].mean().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(6, 5))
bars = ax.bar(gender_avg.index, gender_avg.values,
              color=sns.color_palette("Purples_d", len(gender_avg)))
ax.set_title("Average Spend by Gender", fontsize=14, fontweight="bold", pad=12)
ax.set_xlabel("Gender")
ax.set_ylabel("Avg Total Spent (₹)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x:,.0f}"))

for bar in bars:
    ax.text(bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 100,
            f"₹{bar.get_height():,.0f}",
            ha="center", va="bottom", fontsize=10)

plt.tight_layout()
plt.savefig("chart6_avg_spend_by_gender.png")
plt.show()
print("✅ Chart 6 saved: chart6_avg_spend_by_gender.png")

print("\n🎉 All 6 charts saved! You're ready for Day 5!")