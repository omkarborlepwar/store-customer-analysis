#!/usr/bin/env python3
"""
End-to-end pipeline: Generate data -> Clean -> Analyze -> Visualize -> Report
Run with: python run_pipeline.py
"""
from src.data import generate_data, clean_data
from src.analysis import explore, visualize, report


def main():
    print("=" * 50)
    print("STEP 1: Generate sample customer data")
    print("=" * 50)
    df_raw = generate_data.generate_customers()
    generate_data.DATA_DIR.mkdir(parents=True, exist_ok=True)
    df_raw.to_csv(generate_data.DATA_DIR / "customers.csv", index=False)
    print(f"Saved {len(df_raw)} records\n")

    print("=" * 50)
    print("STEP 2: Clean & feature engineer")
    print("=" * 50)
    df_clean = clean_data.run()
    print()

    print("=" * 50)
    print("STEP 3: Explore & analyze")
    print("=" * 50)
    explore.run()
    print()

    print("=" * 50)
    print("STEP 4: Generate visualizations")
    print("=" * 50)
    visualize.run()
    print()

    print("=" * 50)
    print("STEP 5: Build dashboard + HTML report")
    print("=" * 50)
    report.run()
    print()

    print("=" * 50)
    print("All done! Here's your project structure:")
    print("=" * 50)
    print("""
  data/
    raw/customers.csv              <- Raw generated data

    processed/customers_cleaned.csv <- Cleaned & feature-engineered data

    processed/analysis_*.csv        <- Grouped analysis outputs

    charts/chart1-6_*.png           <- Individual visualizations

    dashboard.png                   <- Consolidated dashboard chart

    customer_report.html            <- Self-contained HTML report

  To launch the interactive dashboard:
    streamlit run src/dashboard/app.py
    """)


if __name__ == "__main__":
    main()
