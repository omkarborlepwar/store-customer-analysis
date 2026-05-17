import pandas as pd
from pathlib import Path


PROCESSED_DIR = Path(__file__).resolve().parents[2] / "data" / "processed"


def load_cleaned(name: str = "customers_cleaned.csv") -> pd.DataFrame:
    return pd.read_csv(PROCESSED_DIR / name, parse_dates=["join_date"])


def sales_by_city(df: pd.DataFrame) -> pd.DataFrame:
    stats = (
        df.groupby("city")
        .agg(
            total_customers=("customer_id", "count"),
            total_revenue=("total_spent", "sum"),
            avg_spent=("total_spent", "mean"),
            avg_purchases=("total_purchases", "mean"),
        )
        .round(2)
        .sort_values("total_revenue", ascending=False)
    )
    print("\n--- Sales by City ---")
    print(stats)
    return stats


def age_group_analysis(df: pd.DataFrame) -> pd.DataFrame:
    bins = [18, 25, 35, 45, 55, 65]
    labels = ["18-25", "26-35", "36-45", "46-55", "56-65"]
    df["age_group"] = pd.cut(df["age"], bins=bins, labels=labels, right=True)
    stats = (
        df.groupby("age_group", observed=True)
        .agg(
            total_customers=("customer_id", "count"),
            avg_spent=("total_spent", "mean"),
            avg_loyalty_points=("loyalty_points", "mean"),
        )
        .round(2)
    )
    print("\n--- Age Group Analysis ---")
    print(stats)
    return stats


def top_customers(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    top = (
        df[["customer_id", "name", "city", "total_spent", "total_purchases", "customer_tier"]]
        .sort_values("total_spent", ascending=False)
        .head(n)
        .reset_index(drop=True)
    )
    top.index += 1
    print(f"\n--- Top {n} Customers ---")
    print(top.to_string())
    return top


def revenue_by_category(df: pd.DataFrame) -> pd.DataFrame:
    stats = (
        df.groupby("preferred_category")
        .agg(
            total_customers=("customer_id", "count"),
            total_revenue=("total_spent", "sum"),
            avg_spent=("total_spent", "mean"),
        )
        .round(2)
        .sort_values("total_revenue", ascending=False)
    )
    print("\n--- Revenue by Category ---")
    print(stats)
    return stats


def monthly_trend(df: pd.DataFrame):
    df["join_month"] = df["join_date"].dt.to_period("M")
    trend = df.groupby("join_month")["customer_id"].count()
    trend.name = "new_customers"
    print("\n--- Monthly Joining Trend (last 12) ---")
    print(trend.tail(12))
    return trend


def tier_analysis(df: pd.DataFrame) -> pd.DataFrame:
    stats = (
        df.groupby("customer_tier")
        .agg(
            total_customers=("customer_id", "count"),
            avg_spent=("total_spent", "mean"),
            avg_purchases=("total_purchases", "mean"),
            avg_loyalty_points=("loyalty_points", "mean"),
        )
        .round(2)
    )
    print("\n--- Tier Analysis ---")
    print(stats)
    return stats


def gender_breakdown(df: pd.DataFrame) -> pd.DataFrame:
    stats = (
        df.groupby("gender")
        .agg(count=("customer_id", "count"), avg_spent=("total_spent", "mean"))
        .round(2)
    )
    print("\n--- Gender Breakdown ---")
    print(stats)
    return stats


def save_results(city, category, top10):
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    city.to_csv(PROCESSED_DIR / "analysis_city.csv")
    category.to_csv(PROCESSED_DIR / "analysis_category.csv")
    top10.to_csv(PROCESSED_DIR / "analysis_top10_customers.csv")
    print(f"\nResults saved to {PROCESSED_DIR}")


def run():
    df = load_cleaned()
    city_stats = sales_by_city(df)
    age_group_analysis(df)
    top = top_customers(df)
    cat_stats = revenue_by_category(df)
    monthly_trend(df)
    tier_analysis(df)
    gender_breakdown(df)
    save_results(city_stats, cat_stats, top)


if __name__ == "__main__":
    run()
