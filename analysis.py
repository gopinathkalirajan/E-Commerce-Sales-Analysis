"""E-Commerce Sales Performance Analysis.  Run:  python analysis.py"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # save charts to files without opening windows
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from matplotlib.ticker import FuncFormatter

BASE = Path(__file__).resolve().parent
CHARTS = BASE / "charts"
TEXT_COLS = ["Order ID", "Customer ID", "Product", "Category", "City"]
NUM_COLS = ["Quantity", "Unit Price", "Revenue"]
BLUE = "#2563eb"

def section(title):
    print(f"\n{'=' * 60}\n{title}\n{'=' * 60}")

def inr(value):
    return f"₹{value:,.0f}"

# ------------------------------------------------------------ 1. Load and clean
def load_and_clean(path):
    df = pd.read_csv(path)
    section("1. DATA QUALITY CHECK (raw data)")
    print(f"Rows: {len(df)}, Columns: {df.shape[1]}")
    print("\nData types:\n", df.dtypes.to_string())
    print("\nMissing values:\n", df.isna().sum().to_string())
    print("\nDistinct City spellings:", df["City"].nunique())
    print("Distinct Category spellings:", df["Category"].nunique())

    # Fix text first, so that hidden duplicates become identical
    for col in TEXT_COLS:
        df[col] = df[col].str.strip()
    df["City"] = df["City"].str.title().replace({"Bangalore": "Bengaluru"})
    df["Category"] = df["Category"].str.title()

    # Correct data types
    df["Date"] = pd.to_datetime(df["Date"], format="%Y-%m-%d")
    df["Unit Price"] = df["Unit Price"].astype(str).str.replace(r"[₹,]", "", regex=True)
    for col in NUM_COLS:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Remove duplicates
    before = len(df)
    df = df.drop_duplicates().copy()
    removed = before - len(df)
    assert df["Order ID"].is_unique, "Same Order ID with conflicting details"

    # Fill missing values using relationships in the data, not guesses
    df["Quantity"] = df["Quantity"].fillna(df["Revenue"] / df["Unit Price"])
    df["Unit Price"] = df["Unit Price"].fillna(df["Revenue"] / df["Quantity"])
    df["Revenue"] = df["Revenue"].fillna(df["Quantity"] * df["Unit Price"])
    category_of = df.dropna(subset=["Category"]).drop_duplicates("Product").set_index("Product")["Category"]
    df["Category"] = df["Category"].fillna(df["Product"].map(category_of))
    df["City"] = df["City"].fillna("Unknown")

    # Validate
    assert df.isna().sum().sum() == 0, "Missing values remain"
    assert (df[NUM_COLS] > 0).all().all(), "Non-positive numbers found"
    assert np.isclose(df["Quantity"] * df["Unit Price"], df["Revenue"]).all(), "Revenue mismatch"
    assert (df.groupby("Product")["Category"].nunique() == 1).all(), "Product in two categories"
    df[NUM_COLS] = df[NUM_COLS].round().astype(int)
    df = df.sort_values(["Date", "Order ID"]).reset_index(drop=True)

    section("2. CLEANING RESULT")
    print(f"Duplicate rows removed: {removed}")
    print(f"Clean rows: {len(df)}")
    print("Missing values left: 0  |  Revenue = Quantity x Unit Price: verified")
    return df

# ------------------------------------------------------------ 2. Explore
def summarise(df, by):
    out = df.groupby(by).agg(Orders=("Order ID", "nunique"), Units=("Quantity", "sum"),
                             Revenue=("Revenue", "sum"))
    out["Share %"] = (out["Revenue"] / out["Revenue"].sum() * 100).round(1)
    out["AOV"] = (out["Revenue"] / out["Orders"]).round(0)
    return out.sort_values("Revenue", ascending=False)

def explore(df):
    total, orders = df["Revenue"].sum(), df["Order ID"].nunique()
    section("3. KEY METRICS")
    print(f"Total revenue       : {inr(total)}")
    print(f"Total orders        : {orders:,}")
    print(f"Average order value : {inr(total / orders)}")
    print(f"Median order value  : {inr(df['Revenue'].median())}")
    print(f"Units sold          : {df['Quantity'].sum():,}")

    products, categories, cities = (summarise(df, c) for c in ["Product", "Category", "City"])
    monthly = df.groupby(df["Date"].dt.to_period("M"))["Revenue"].agg(["sum", "count"])
    monthly.columns = ["Revenue", "Orders"]
    monthly["Growth %"] = (monthly["Revenue"].pct_change() * 100).round(1)

    section("4. PRODUCTS")
    print("Best sellers by UNITS:\n", products.sort_values("Units", ascending=False).head(5).to_string())
    print("\nTop 10 by REVENUE:\n", products.head(10).to_string())
    section("5. CATEGORIES");  print(categories.to_string())
    section("6. CITIES");      print(cities.to_string())
    section("7. MONTHLY TREND"); print(monthly.to_string())

    section("8. CUSTOMER BEHAVIOUR")
    cust = df.groupby("Customer ID").agg(Orders=("Order ID", "nunique"), Revenue=("Revenue", "sum"))
    repeat = cust["Orders"] > 1
    print(f"Unique customers           : {len(cust)}")
    print(f"Repeat customers           : {repeat.sum()} ({repeat.mean():.1%})")
    print(f"Revenue from repeat buyers : {cust.loc[repeat, 'Revenue'].sum() / total:.1%}")
    top = cust["Revenue"].nlargest(int(np.ceil(len(cust) * 0.2))).sum()
    print(f"Revenue from top 20%       : {top / total:.1%}")
    print(f"Single-unit orders         : {(df['Quantity'] == 1).mean():.1%}")
    print(f"Quantity-Revenue correlation: {df['Quantity'].corr(df['Revenue']):.2f}")
    big = df["Revenue"] >= df["Revenue"].quantile(0.9)
    print(f"Revenue from largest 10% of orders: {df.loc[big, 'Revenue'].sum() / total:.1%}")
    return products, categories, cities, monthly

# ------------------------------------------------------------ 3. Visualise
def money(x, _=None):
    return f"₹{x / 1e5:,.1f}L" if x >= 1e5 else f"₹{x / 1e3:,.0f}K"

def save(fig, name):
    fig.tight_layout()
    fig.savefig(CHARTS / name, dpi=160)
    plt.close(fig)
    print("Saved charts/" + name)

def bar_chart(data, title, name):
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(x=data["Revenue"], y=data.index, color=BLUE, ax=ax)
    ax.bar_label(ax.containers[0], padding=4,
                 labels=[f"{money(r)} ({s}%)" for r, s in zip(data["Revenue"], data["Share %"])])
    ax.set_xlim(0, data["Revenue"].max() * 1.22)
    ax.xaxis.set_major_formatter(FuncFormatter(money))
    ax.set(title=title, xlabel="Revenue (L = lakh = 100,000)", ylabel="")
    save(fig, name)

def visualise(df, products, categories, cities, monthly):
    section("9. CHARTS")
    CHARTS.mkdir(exist_ok=True)
    sns.set_theme(style="whitegrid")
    plt.rcParams.update({"axes.titlesize": 14, "axes.titleweight": "bold"})

    fig, ax = plt.subplots(figsize=(11, 5.5))
    labels = monthly.index.strftime("%b")
    ax.plot(labels, monthly["Revenue"], marker="o", lw=2.5, color=BLUE)
    values = monthly["Revenue"].to_list()
    for i, (x, y) in enumerate(zip(labels, values)):
        neighbours = values[max(i - 1, 0):i] + values[i + 1:i + 2]
        offset = -18 if y < min(neighbours) else 9  # put labels of dips below the point
        ax.annotate(money(y), (x, y), xytext=(0, offset), textcoords="offset points",
                    ha="center", fontsize=9, bbox=dict(fc="white", ec="none", pad=1))
    ax.set_ylim(0, monthly["Revenue"].max() * 1.15)
    ax.yaxis.set_major_formatter(FuncFormatter(money))
    ax.set(title="Monthly Sales Trend, 2026", xlabel="Month", ylabel="Revenue")
    save(fig, "1_monthly_sales_trend.png")

    bar_chart(categories, "Revenue by Category", "2_category_revenue.png")
    bar_chart(products.head(10), "Top 10 Products by Revenue", "3_top_10_products.png")
    bar_chart(cities, "Sales by City", "4_city_sales.png")

    fig, ax = plt.subplots(figsize=(10, 6))
    jitter = np.random.default_rng(0).uniform(-0.18, 0.18, len(df))  # reduces overlap
    sns.scatterplot(data=df, x=df["Quantity"] + jitter, y="Revenue", hue="Category", alpha=0.6, ax=ax)
    ax.set_yscale("log")
    ax.set_xticks(range(1, df["Quantity"].max() + 1))
    ax.yaxis.set_major_formatter(FuncFormatter(money))
    ax.set(title="Quantity vs Revenue per Order", xlabel="Units in order", ylabel="Revenue (log scale)")
    ax.legend(bbox_to_anchor=(1.01, 1), loc="upper left")
    save(fig, "5_quantity_vs_revenue.png")

def main():
    df = load_and_clean(BASE / "dataset.csv")
    results = explore(df)
    visualise(df, *results)
    df.to_csv(BASE / "cleaned_dataset.csv", index=False)
    print("\nSaved cleaned_dataset.csv\nAnalysis complete.")

if __name__ == "__main__":
    main()
