# ============================================
# Store Customer Analysis — Streamlit Web App
# Combines Day 4 (charts) + Day 5 (dashboard)
# ============================================
# Run with: streamlit run app.py
# ============================================

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from datetime import date

# ============================================
# Page config — must be first Streamlit call
# ============================================

st.set_page_config(
    page_title="Store Customer Dashboard",
    page_icon="🛒",
    layout="wide"
)

# ============================================
# Custom CSS styling
# ============================================

st.markdown("""
<style>
    .metric-card {
        background: #f8f9fa;
        border-radius: 10px;
        padding: 16px 20px;
        text-align: center;
        border: 1px solid #e9ecef;
    }
    .metric-value { font-size: 26px; font-weight: 700; color: #1D9E75; margin: 0; }
    .metric-label { font-size: 13px; color: #888; margin: 4px 0 0; }
    .section-header {
        font-size: 18px; font-weight: 600;
        color: #1D9E75; border-bottom: 2px solid #e0f5ed;
        padding-bottom: 6px; margin: 1.5rem 0 1rem;
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# Load data — with error handling
# ============================================

@st.cache_data
def load_data():
    df = pd.read_csv("customers_cleaned.csv", parse_dates=["join_date"])
    bins = [18, 25, 35, 45, 55, 65]
    labels = ["18–25", "26–35", "36–45", "46–55", "56–65"]
    df["age_group"] = pd.cut(df["age"], bins=bins, labels=labels, right=True)
    df["join_month"] = df["join_date"].dt.to_period("M")
    return df

try:
    df = load_data()
except FileNotFoundError:
    st.error("❌ customers_cleaned.csv not found! Make sure it's in the same folder as app.py.")
    st.stop()

# ============================================
# Sidebar — filters
# ============================================

st.sidebar.image("https://img.icons8.com/fluency/96/shopping-cart.png", width=60)
st.sidebar.title("Filters")

all_cities = sorted(df["city"].unique().tolist())
selected_cities = st.sidebar.multiselect(
    "Filter by city",
    options=all_cities,
    default=all_cities
)

all_tiers = ["Bronze", "Silver", "Gold"]
selected_tiers = st.sidebar.multiselect(
    "Filter by tier",
    options=all_tiers,
    default=all_tiers
)

all_categories = sorted(df["preferred_category"].unique().tolist())
selected_categories = st.sidebar.multiselect(
    "Filter by category",
    options=all_categories,
    default=all_categories
)

active_filter = st.sidebar.radio(
    "Customer status",
    options=["All", "Active only", "Inactive only"],
    index=0
)

st.sidebar.markdown("---")
st.sidebar.caption(f"Last updated: {date.today().strftime('%B %d, %Y')}")

# Apply filters
filtered = df[
    df["city"].isin(selected_cities) &
    df["customer_tier"].isin(selected_tiers) &
    df["preferred_category"].isin(selected_categories)
]
if active_filter == "Active only":
    filtered = filtered[filtered["is_active"] == True]
elif active_filter == "Inactive only":
    filtered = filtered[filtered["is_active"] == False]

# ============================================
# Header
# ============================================

st.title("🛒 Store Customer Analysis Dashboard")
st.caption(f"Showing {len(filtered):,} of {len(df):,} customers based on filters")
st.markdown("---")

# ============================================
# Key Metrics Row
# ============================================

st.markdown('<p class="section-header">Key Metrics</p>', unsafe_allow_html=True)

col1, col2, col3, col4, col5, col6 = st.columns(6)

with col1:
    st.markdown(f"""<div class="metric-card">
        <p class="metric-value">{len(filtered):,}</p>
        <p class="metric-label">Total customers</p></div>""", unsafe_allow_html=True)

with col2:
    active = filtered["is_active"].sum()
    st.markdown(f"""<div class="metric-card">
        <p class="metric-value">{active:,}</p>
        <p class="metric-label">Active customers</p></div>""", unsafe_allow_html=True)

with col3:
    revenue = filtered["total_spent"].sum()
    st.markdown(f"""<div class="metric-card">
        <p class="metric-value">₹{revenue/100000:.1f}L</p>
        <p class="metric-label">Total revenue</p></div>""", unsafe_allow_html=True)

with col4:
    avg = filtered["total_spent"].mean()
    st.markdown(f"""<div class="metric-card">
        <p class="metric-value">₹{avg:,.0f}</p>
        <p class="metric-label">Avg spend</p></div>""", unsafe_allow_html=True)

with col5:
    top_city = filtered.groupby("city")["total_spent"].sum().idxmax() if len(filtered) > 0 else "N/A"
    st.markdown(f"""<div class="metric-card">
        <p class="metric-value" style="font-size:18px">{top_city}</p>
        <p class="metric-label">Top city</p></div>""", unsafe_allow_html=True)

with col6:
    top_cat = filtered.groupby("preferred_category")["total_spent"].sum().idxmax() if len(filtered) > 0 else "N/A"
    st.markdown(f"""<div class="metric-card">
        <p class="metric-value" style="font-size:16px">{top_cat}</p>
        <p class="metric-label">Top category</p></div>""", unsafe_allow_html=True)

st.markdown("---")

# ============================================
# Charts Row 1: City + Age
# ============================================

sns.set_theme(style="whitegrid")
st.markdown('<p class="section-header">Revenue & Demographics</p>', unsafe_allow_html=True)

col_a, col_b = st.columns(2)

with col_a:
    city_rev = filtered.groupby("city")["total_spent"].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(7, 4))
    bars = ax.bar(city_rev.index, city_rev.values,
                  color=sns.color_palette("Blues_d", len(city_rev)))
    ax.set_title("Revenue by City", fontsize=13, fontweight="bold")
    ax.set_ylabel("Revenue (₹)")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x/1000:.0f}K"))
    plt.xticks(rotation=30, ha="right", fontsize=8)
    for bar in bars:
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 100,
                f"₹{bar.get_height()/1000:.1f}K", ha="center", fontsize=7)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with col_b:
    age_counts = filtered["age_group"].value_counts().sort_index()
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.pie(age_counts.values, labels=age_counts.index, autopct="%1.1f%%",
           startangle=140, colors=sns.color_palette("Set2", len(age_counts)),
           pctdistance=0.82)
    ax.set_title("Age Distribution", fontsize=13, fontweight="bold")
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

# ============================================
# Chart Row 2: Monthly trend (full width)
# ============================================

st.markdown('<p class="section-header">Customer Growth Trend</p>', unsafe_allow_html=True)

monthly = filtered.groupby("join_month")["customer_id"].count()
monthly.index = monthly.index.astype(str)

fig, ax = plt.subplots(figsize=(12, 4))
ax.plot(monthly.index, monthly.values,
        marker="o", linewidth=2, color="#1D9E75", markersize=4)
ax.fill_between(monthly.index, monthly.values, alpha=0.15, color="#1D9E75")
ax.set_title("New Customers Joining Per Month", fontsize=13, fontweight="bold")
ax.set_ylabel("New Customers")
plt.xticks(rotation=45, ha="right", fontsize=8)
plt.tight_layout()
st.pyplot(fig)
plt.close()

# ============================================
# Chart Row 3: Category + Tier + Gender
# ============================================

st.markdown('<p class="section-header">Category, Tier & Gender Breakdown</p>', unsafe_allow_html=True)

col_c, col_d, col_e = st.columns(3)

with col_c:
    cat_rev = filtered.groupby("preferred_category")["total_spent"].sum().sort_values()
    fig, ax = plt.subplots(figsize=(5, 4))
    ax.barh(cat_rev.index, cat_rev.values,
            color=sns.color_palette("Oranges_d", len(cat_rev)))
    ax.set_title("Revenue by Category", fontsize=12, fontweight="bold")
    ax.set_xlabel("Revenue (₹)")
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x/1000:.0f}K"))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with col_d:
    tier_order = ["Bronze", "Silver", "Gold"]
    tier_colors_list = ["#CD7F32", "#A8A9AD", "#FFD700"]
    tier_counts = filtered["customer_tier"].value_counts().reindex(tier_order).fillna(0)
    fig, ax = plt.subplots(figsize=(5, 4))
    bars = ax.bar(tier_counts.index, tier_counts.values,
                  color=tier_colors_list, edgecolor="white", linewidth=1.5)
    ax.set_title("Loyalty Tier Breakdown", fontsize=12, fontweight="bold")
    ax.set_ylabel("Customers")
    for bar in bars:
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                str(int(bar.get_height())), ha="center", fontweight="bold", fontsize=10)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with col_e:
    gender_avg = filtered.groupby("gender")["total_spent"].mean().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(5, 4))
    bars = ax.bar(gender_avg.index, gender_avg.values,
                  color=sns.color_palette("Purples_d", len(gender_avg)))
    ax.set_title("Avg Spend by Gender", fontsize=12, fontweight="bold")
    ax.set_ylabel("Avg Spent (₹)")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x:,.0f}"))
    for bar in bars:
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 100,
                f"₹{bar.get_height():,.0f}", ha="center", fontsize=9)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

# ============================================
# Top 10 Customers Table
# ============================================

st.markdown("---")
st.markdown('<p class="section-header">Top 10 Customers by Total Spent</p>', unsafe_allow_html=True)

top10 = filtered[["customer_id", "name", "city", "total_purchases",
                   "total_spent", "customer_tier", "is_active"]]\
        .sort_values("total_spent", ascending=False)\
        .head(10)\
        .reset_index(drop=True)

top10.index += 1
top10["total_spent"] = top10["total_spent"].apply(lambda x: f"₹{x:,.0f}")
top10["is_active"] = top10["is_active"].apply(lambda x: "✅ Active" if x else "❌ Inactive")
top10.columns = ["#", "Name", "City", "Purchases", "Total Spent", "Tier", "Status"]
top10 = top10.rename_axis(None)

st.dataframe(top10, use_container_width=True)

# ============================================
# Key Insights
# ============================================

st.markdown("---")
st.markdown('<p class="section-header">Key Insights</p>', unsafe_allow_html=True)

if len(filtered) > 0:
    col_i1, col_i2 = st.columns(2)
    with col_i1:
        st.info(f"🏙️ **{top_city}** is the highest revenue-generating city.")
        st.info(f"🛍️ **{top_cat}** is the top product category by revenue.")
        st.info(f"👥 **{active:,}** of {len(filtered):,} customers are active ({active/len(filtered)*100:.0f}%).")
    with col_i2:
        gold_count = len(filtered[filtered["customer_tier"] == "Gold"])
        st.success(f"🥇 **{gold_count}** Gold tier customers — your most valuable segment.")
        st.success(f"💰 Average customer spends **₹{avg:,.0f}** in total.")
        best_age = filtered.groupby("age_group", observed=True)["total_spent"].mean().idxmax()
        st.success(f"📊 Age group **{best_age}** has the highest average spend.")

# ============================================
# Raw data explorer
# ============================================

st.markdown("---")
with st.expander("🔍 Explore raw data"):
    st.dataframe(filtered.reset_index(drop=True), use_container_width=True)
    st.caption(f"{len(filtered)} rows × {len(filtered.columns)} columns")

st.markdown("---")
st.caption("Built with Python · pandas · matplotlib · seaborn · Streamlit")
