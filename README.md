# Store Customer Analysis

An end-to-end customer data analysis project demonstrating the full data analytics pipeline: **data generation → cleaning → exploration → visualization → reporting**.

## Project Structure

```
├── data/
│   ├── raw/              # Raw generated customer data (CSV)
│   └── processed/        # Cleaned data + analysis outputs
├── outputs/
│   ├── charts/           # 6 individual chart PNGs
│   ├── dashboard.png     # Consolidated dashboard chart
│   └── customer_report.html  # Self-contained HTML report
├── src/
│   ├── data/
│   │   ├── generate_data.py   # Synthetic customer data generation
│   │   └── clean_data.py      # Data cleaning + feature engineering
│   ├── analysis/
│   │   ├── explore.py         # Statistical analysis & grouping
│   │   ├── visualize.py       # 6 chart visualizations
│   │   └── report.py          # Dashboard chart + HTML report
│   └── dashboard/
│       └── app.py             # Streamlit interactive dashboard
├── run_pipeline.py      # One-command end-to-end pipeline
├── requirements.txt
└── README.md
```

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the full pipeline
python run_pipeline.py

# 3. Launch interactive dashboard
streamlit run src/dashboard/app.py
```

## What It Does

| Step | Script | Output |
|------|--------|--------|
| Generate | `src/data/generate_data.py` | 200 synthetic customer records |
| Clean | `src/data/clean_data.py` | Cleaned data with feature engineering (tier, avg spend) |
| Analyze | `src/analysis/explore.py` | Grouped stats by city, age, category, tier, gender |
| Visualize | `src/analysis/visualize.py` | 6 charts (revenue, age, trends, tiers, etc.) |
| Report | `src/analysis/report.py` | Consolidated dashboard + HTML report |
| Dashboard | `src/dashboard/app.py` | Interactive Streamlit web app with filters |

## Key Features

- **Synthetic data generation** using Faker (reproducible with seed=42)
- **Data cleaning**: type fixing, missing check, feature engineering (customer tier, avg spend per purchase)
- **Exploratory analysis**: grouping by city, age group, category, gender, and loyalty tier
- **6 publication-quality visualizations** using matplotlib + seaborn
- **Interactive Streamlit dashboard** with city/tier/category/status filters
- **Self-contained HTML report** with embedded metrics, charts, and top-10 table

## Skills Demonstrated

`Python` `pandas` `matplotlib` `seaborn` `streamlit` `faker` `data cleaning` `EDA` `data visualization` `feature engineering`
