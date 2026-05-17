import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from pathlib import Path


PROCESSED_DIR = Path(__file__).resolve().parents[2] / "data" / "processed"
CHART_DIR = Path(__file__).resolve().parents[2] / "outputs" / "charts"


sns.set_theme(style="whitegrid")
plt.rcParams["figure.dpi"] = 120
plt.rcParams["font.size"] = 11


def load_cleaned(name: str = "customers_cleaned.csv") -> pd.DataFrame:
    return pd.read_csv(PROCESSED_DIR / name, parse_dates=["join_date"])


def chart_revenue_by_city(df: pd.DataFrame):
    city_revenue = df.groupby("city")["total_spent"].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(city_revenue.index, city_revenue.values,
                  color=sns.color_palette("Blues_d", len(city_revenue)))
    ax.set_title("Total Revenue by City", fontsize=14, fontweight="bold", pad=12)
    ax.set_ylabel("Total Revenue (Rs.)")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"Rs.{x:,.0f}"))
    plt.xticks(rotation=30, ha="right")
    for bar in bars:
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 200,
                f"Rs.{bar.get_height():,.0f}", ha="center", va="bottom", fontsize=9)
    plt.tight_layout()
    fig.savefig(CHART_DIR / "chart1_revenue_by_city.png")
    plt.close()
    print("[OK] chart1_revenue_by_city.png")


def chart_age_distribution(df: pd.DataFrame):
    bins = [18, 25, 35, 45, 55, 65]
    labels = ["18-25", "26-35", "36-45", "46-55", "56-65"]
    df["age_group"] = pd.cut(df["age"], bins=bins, labels=labels, right=True)
    age_counts = df["age_group"].value_counts().sort_index()
    fig, ax = plt.subplots(figsize=(7, 7))
    _, _, autotexts = ax.pie(
        age_counts.values, labels=age_counts.index, autopct="%1.1f%%",
        startangle=140, colors=sns.color_palette("Set2", len(age_counts)),
        pctdistance=0.82)
    for at in autotexts:
        at.set_fontsize(10)
    ax.set_title("Customer Age Distribution", fontsize=14, fontweight="bold", pad=16)
    plt.tight_layout()
    fig.savefig(CHART_DIR / "chart2_age_distribution.png")
    plt.close()
    print("[OK] chart2_age_distribution.png")


def chart_monthly_joins(df: pd.DataFrame):
    df["join_month"] = df["join_date"].dt.to_period("M")
    monthly = df.groupby("join_month")["customer_id"].count()
    monthly.index = monthly.index.astype(str)
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(monthly.index, monthly.values, marker="o", linewidth=2, color="#1D9E75", markersize=5)
    ax.fill_between(monthly.index, monthly.values, alpha=0.15, color="#1D9E75")
    ax.set_title("New Customers Joining Per Month", fontsize=14, fontweight="bold", pad=12)
    ax.set_ylabel("New Customers")
    plt.xticks(rotation=45, ha="right", fontsize=9)
    plt.tight_layout()
    fig.savefig(CHART_DIR / "chart3_monthly_joins.png")
    plt.close()
    print("[OK] chart3_monthly_joins.png")


def chart_revenue_by_category(df: pd.DataFrame):
    cat_revenue = df.groupby("preferred_category")["total_spent"].sum().sort_values()
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(cat_revenue.index, cat_revenue.values,
                   color=sns.color_palette("Oranges_d", len(cat_revenue)))
    ax.set_title("Revenue by Product Category", fontsize=14, fontweight="bold", pad=12)
    ax.set_xlabel("Total Revenue (Rs.)")
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"Rs.{x:,.0f}"))
    for bar in bars:
        ax.text(bar.get_width() + 500, bar.get_y() + bar.get_height() / 2,
                f"Rs.{bar.get_width():,.0f}", va="center", fontsize=9)
    plt.tight_layout()
    fig.savefig(CHART_DIR / "chart4_revenue_by_category.png")
    plt.close()
    print("[OK] chart4_revenue_by_category.png")


def chart_customer_tiers(df: pd.DataFrame):
    tier_order = ["Bronze", "Silver", "Gold"]
    tier_colors = {"Bronze": "#CD7F32", "Silver": "#A8A9AD", "Gold": "#FFD700"}
    tier_counts = df["customer_tier"].value_counts().reindex(tier_order)
    fig, ax = plt.subplots(figsize=(7, 5))
    bars = ax.bar(tier_counts.index, tier_counts.values,
                  color=[tier_colors[t] for t in tier_counts.index],
                  edgecolor="white", linewidth=1.5)
    ax.set_title("Customers by Loyalty Tier", fontsize=14, fontweight="bold", pad=12)
    ax.set_ylabel("Number of Customers")
    for bar in bars:
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1,
                str(int(bar.get_height())), ha="center", va="bottom",
                fontsize=11, fontweight="bold")
    plt.tight_layout()
    fig.savefig(CHART_DIR / "chart5_customer_tiers.png")
    plt.close()
    print("[OK] chart5_customer_tiers.png")


def chart_avg_spend_by_gender(df: pd.DataFrame):
    gender_avg = df.groupby("gender")["total_spent"].mean().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(6, 5))
    bars = ax.bar(gender_avg.index, gender_avg.values,
                  color=sns.color_palette("Purples_d", len(gender_avg)))
    ax.set_title("Average Spend by Gender", fontsize=14, fontweight="bold", pad=12)
    ax.set_ylabel("Avg Total Spent (Rs.)")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"Rs.{x:,.0f}"))
    for bar in bars:
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 100,
                f"Rs.{bar.get_height():,.0f}", ha="center", va="bottom", fontsize=10)
    plt.tight_layout()
    fig.savefig(CHART_DIR / "chart6_avg_spend_by_gender.png")
    plt.close()
    print("[OK] chart6_avg_spend_by_gender.png")


def run():
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    df = load_cleaned()
    chart_revenue_by_city(df)
    chart_age_distribution(df)
    chart_monthly_joins(df)
    chart_revenue_by_category(df)
    chart_customer_tiers(df)
    chart_avg_spend_by_gender(df)
    print(f"\nAll 6 charts saved to {CHART_DIR}")


if __name__ == "__main__":
    run()
