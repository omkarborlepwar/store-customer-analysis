import pandas as pd
from pathlib import Path


RAW_DIR = Path(__file__).resolve().parents[2] / "data" / "raw"
PROCESSED_DIR = Path(__file__).resolve().parents[2] / "data" / "processed"


def load_data(path: Path) -> pd.DataFrame:
    return pd.read_csv(path)


def add_features(df: pd.DataFrame) -> pd.DataFrame:
    df["join_date"] = pd.to_datetime(df["join_date"])
    df["is_active"] = df["is_active"].astype(bool)
    df["avg_spend_per_purchase"] = (df["total_spent"] / df["total_purchases"]).round(2)

    def assign_tier(spent):
        if spent >= 30000:
            return "Gold"
        elif spent >= 15000:
            return "Silver"
        else:
            return "Bronze"

    df["customer_tier"] = df["total_spent"].apply(assign_tier)
    return df


def run(input_name: str = "customers.csv", output_name: str = "customers_cleaned.csv") -> pd.DataFrame:
    input_path = RAW_DIR / input_name
    output_path = PROCESSED_DIR / output_name

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    df = load_data(input_path)
    print(f"Loaded {len(df)} rows from {input_path}")

    df = add_features(df)
    print(f"Active customers: {df['is_active'].sum()}")
    print(f"Customer tiers:\n{df['customer_tier'].value_counts()}")

    df.to_csv(output_path, index=False)
    print(f"Cleaned data saved -> {output_path}")
    return df


if __name__ == "__main__":
    run()
