import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import matplotlib.ticker as mticker
import seaborn as sns
from pathlib import Path
from datetime import date


PROCESSED_DIR = Path(__file__).resolve().parents[2] / "data" / "processed"
OUTPUT_DIR = Path(__file__).resolve().parents[2] / "outputs"


sns.set_theme(style="whitegrid")
plt.rcParams["figure.dpi"] = 120


def load_cleaned(name: str = "customers_cleaned.csv") -> pd.DataFrame:
    return pd.read_csv(PROCESSED_DIR / name, parse_dates=["join_date"])


def prepare_data(df: pd.DataFrame):
    bins = [18, 25, 35, 45, 55, 65]
    labels = ["18-25", "26-35", "36-45", "46-55", "56-65"]
    df["age_group"] = pd.cut(df["age"], bins=bins, labels=labels, right=True)
    df["join_month"] = df["join_date"].dt.to_period("M")
    return df


def build_dashboard_chart(df: pd.DataFrame, save_path: Path):
    city_revenue = df.groupby("city")["total_spent"].sum().sort_values(ascending=False)
    age_counts = df["age_group"].value_counts().sort_index()
    monthly = df.groupby("join_month")["customer_id"].count()
    monthly.index = monthly.index.astype(str)
    cat_revenue = df.groupby("preferred_category")["total_spent"].sum().sort_values()
    tier_order = ["Bronze", "Silver", "Gold"]
    tier_colors = ["#CD7F32", "#A8A9AD", "#FFD700"]
    tier_counts = df["customer_tier"].value_counts().reindex(tier_order)

    total_revenue = df["total_spent"].sum()
    total_customers = len(df)
    active_customers = df["is_active"].sum()
    avg_spent = df["total_spent"].mean()
    top_city = city_revenue.index[0]
    top_category = cat_revenue.index[-1]

    fig = plt.figure(figsize=(20, 22))
    fig.suptitle("Store Customer Analysis Dashboard",
                 fontsize=20, fontweight="bold", y=0.98)
    gs = gridspec.GridSpec(4, 2, figure=fig, hspace=0.5, wspace=0.35)

    # Chart 1: Revenue by City
    ax1 = fig.add_subplot(gs[0, 0])
    bars = ax1.bar(city_revenue.index, city_revenue.values,
                   color=sns.color_palette("Blues_d", len(city_revenue)))
    ax1.set_title("Revenue by City", fontweight="bold")
    ax1.set_ylabel("Revenue (Rs.)")
    ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"Rs.{x/1000:.0f}K"))
    plt.setp(ax1.get_xticklabels(), rotation=30, ha="right", fontsize=8)
    for bar in bars:
        ax1.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 100,
                 f"Rs.{bar.get_height()/1000:.1f}K", ha="center", fontsize=7)

    # Chart 2: Age Distribution
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.pie(age_counts.values, labels=age_counts.index, autopct="%1.1f%%",
            startangle=140, colors=sns.color_palette("Set2", len(age_counts)),
            pctdistance=0.82)
    ax2.set_title("Customer Age Distribution", fontweight="bold")

    # Chart 3: Monthly Joins
    ax3 = fig.add_subplot(gs[1, :])
    ax3.plot(monthly.index, monthly.values, marker="o", linewidth=2,
             color="#1D9E75", markersize=4)
    ax3.fill_between(monthly.index, monthly.values, alpha=0.15, color="#1D9E75")
    ax3.set_title("New Customers Joining Per Month", fontweight="bold")
    ax3.set_ylabel("New Customers")
    plt.setp(ax3.get_xticklabels(), rotation=45, ha="right", fontsize=8)

    # Chart 4: Revenue by Category
    ax4 = fig.add_subplot(gs[2, 0])
    ax4.barh(cat_revenue.index, cat_revenue.values,
             color=sns.color_palette("Oranges_d", len(cat_revenue)))
    ax4.set_title("Revenue by Category", fontweight="bold")
    ax4.set_xlabel("Revenue (Rs.)")
    ax4.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"Rs.{x/1000:.0f}K"))

    # Chart 5: Customer Tiers
    ax5 = fig.add_subplot(gs[2, 1])
    bars5 = ax5.bar(tier_counts.index, tier_counts.values,
                    color=tier_colors, edgecolor="white", linewidth=1.5)
    ax5.set_title("Customers by Loyalty Tier", fontweight="bold")
    ax5.set_ylabel("Count")
    for bar in bars5:
        ax5.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.5,
                 str(int(bar.get_height())), ha="center", fontweight="bold")

    # Chart 6: Key Metrics Summary Table
    ax6 = fig.add_subplot(gs[3, :])
    ax6.axis("off")
    metrics = [
        ["Total Customers", f"{total_customers:,}"],
        ["Active Customers", f"{active_customers:,}"],
        ["Total Revenue", f"Rs.{total_revenue:,.0f}"],
        ["Avg Spend / Customer", f"Rs.{avg_spent:,.0f}"],
        ["Top City", top_city],
        ["Top Category", top_category],
    ]
    table = ax6.table(cellText=metrics, colLabels=["Metric", "Value"],
                      loc="center", cellLoc="center")
    table.auto_set_font_size(False)
    table.set_fontsize(12)
    table.scale(1, 2.2)
    for j in range(2):
        table[0, j].set_facecolor("#1D9E75")
        table[0, j].set_text_props(color="white", fontweight="bold")
    for i in range(1, len(metrics) + 1):
        for j in range(2):
            table[i, j].set_facecolor("#f0f0f0" if i % 2 == 0 else "white")
    ax6.set_title("Key Metrics Summary", fontweight="bold", pad=10)

    fig.savefig(save_path, bbox_inches="tight")
    plt.close()
    print(f"Dashboard saved -> {save_path}")
    return locals()


def generate_html_report(df: pd.DataFrame, metrics: dict, save_path: Path):
    today = date.today().strftime("%B %d, %Y")

    top10 = (
        df[["customer_id", "name", "city", "total_spent", "customer_tier"]]
        .sort_values("total_spent", ascending=False)
        .head(10)
        .reset_index(drop=True)
    )
    top10.index += 1

    rows_html = ""
    for i, row in top10.iterrows():
        tier_badge = {
            "Gold": "background:#FFD700;color:#5a3e00",
            "Silver": "background:#A8A9AD;color:#1a1a1a",
            "Bronze": "background:#CD7F32;color:#fff",
        }.get(row["customer_tier"], "")
        rows_html += f"""
    <tr>
      <td>{i}</td>
      <td>{row['name']}</td>
      <td>{row['city']}</td>
      <td>Rs.{row['total_spent']:,.0f}</td>
      <td><span style="padding:3px 10px;border-radius:12px;font-size:12px;font-weight:600;{tier_badge}">{row['customer_tier']}</span></td>
    </tr>"""

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Store Customer Analysis Report</title>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 0; padding: 0; background: #f5f5f5; color: #333; }}
    .header {{ background: #1D9E75; color: white; padding: 32px 40px; }}
    .header h1 {{ margin: 0; font-size: 28px; }}
    .header p {{ margin: 6px 0 0; opacity: 0.85; font-size: 14px; }}
    .container {{ max-width: 960px; margin: 32px auto; padding: 0 20px; }}
    .metrics {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin-bottom: 32px; }}
    .metric-card {{ background: white; border-radius: 10px; padding: 20px; text-align: center; box-shadow: 0 1px 4px rgba(0,0,0,0.08); }}
    .metric-card .num {{ font-size: 28px; font-weight: 700; color: #1D9E75; }}
    .metric-card .label {{ font-size: 13px; color: #888; margin-top: 4px; }}
    .section {{ background: white; border-radius: 10px; padding: 24px; margin-bottom: 24px; box-shadow: 0 1px 4px rgba(0,0,0,0.08); }}
    .section h2 {{ font-size: 18px; margin: 0 0 16px; color: #1D9E75; border-bottom: 2px solid #e0f5ed; padding-bottom: 8px; }}
    .dashboard-img {{ width: 100%; border-radius: 8px; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 14px; }}
    th {{ background: #1D9E75; color: white; padding: 10px 14px; text-align: left; }}
    td {{ padding: 10px 14px; border-bottom: 1px solid #f0f0f0; }}
    tr:hover td {{ background: #f9f9f9; }}
    .insights li {{ margin-bottom: 10px; line-height: 1.6; }}
    .footer {{ text-align: center; padding: 24px; font-size: 13px; color: #aaa; }}
  </style>
</head>
<body>
  <div class="header">
    <h1>Store Customer Analysis Report</h1>
    <p>Generated on {today} &nbsp;|&nbsp; Python Data Analysis Project</p>
  </div>

  <div class="container">

    <div class="metrics">
      <div class="metric-card"><div class="num">{metrics['total_customers']:,}</div><div class="label">Total Customers</div></div>
      <div class="metric-card"><div class="num">{metrics['active_customers']:,}</div><div class="label">Active Customers</div></div>
      <div class="metric-card"><div class="num">Rs.{metrics['total_revenue']/100000:.1f}L</div><div class="label">Total Revenue</div></div>
      <div class="metric-card"><div class="num">Rs.{metrics['avg_spent']:,.0f}</div><div class="label">Avg Spend / Customer</div></div>
      <div class="metric-card"><div class="num">{metrics['top_city']}</div><div class="label">Top City</div></div>
      <div class="metric-card"><div class="num">{metrics['top_category']}</div><div class="label">Top Category</div></div>
    </div>

    <div class="section">
      <h2>Full Dashboard</h2>
      <img src="dashboard.png" class="dashboard-img" alt="Dashboard">
    </div>

    <div class="section">
      <h2>Top 10 Customers</h2>
      <table>
        <tr><th>#</th><th>Name</th><th>City</th><th>Total Spent</th><th>Tier</th></tr>
        {rows_html}
      </table>
    </div>

    <div class="section insights">
      <h2>Key Insights</h2>
      <ul>
        <li><strong>{metrics['top_city']}</strong> is the highest revenue-generating city in your store network.</li>
        <li><strong>{metrics['top_category']}</strong> is the most popular product category by total revenue.</li>
        <li><strong>{metrics['active_customers']}</strong> out of {metrics['total_customers']} customers are currently active ({metrics['active_customers']/metrics['total_customers']*100:.0f}%).</li>
        <li>The average customer spends <strong>Rs.{metrics['avg_spent']:,.0f}</strong> in total across all purchases.</li>
        <li>Gold tier customers represent your most loyal and high-value segment — focus retention efforts here.</li>
      </ul>
    </div>

  </div>
  <div class="footer">Store Customer Analysis Project &mdash; Built with Python, pandas & matplotlib</div>
</body>
</html>"""

    save_path.parent.mkdir(parents=True, exist_ok=True)
    save_path.write_text(html, encoding="utf-8")
    print(f"HTML report saved -> {save_path}")


def run():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df = load_cleaned()
    df = prepare_data(df)

    chart_path = OUTPUT_DIR / "dashboard.png"
    metrics = build_dashboard_chart(df, chart_path)

    report_path = OUTPUT_DIR / "customer_report.html"
    generate_html_report(df, metrics, report_path)

    print("Done!")


if __name__ == "__main__":
    run()
