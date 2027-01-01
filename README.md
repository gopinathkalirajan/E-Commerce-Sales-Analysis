# E-Commerce Sales Performance Analysis

An end-to-end portfolio project exploring e-commerce sales performance using Python and an interactive browser-based dashboard.

> **Dataset note:** This project uses practice/sample data. The figures are for learning and demonstration, not actual company results.

## Project overview

The analysis covers 1,200 cleaned orders across 2026 and examines revenue trends, product/category performance, city-level sales, order behaviour, and repeat customers.

## Dashboard highlights

- KPI cards for total revenue, total orders, average order value, repeat customers, and single-unit orders
- Monthly sales trend with quarter filters
- Revenue breakdown by category
- Product and city analysis
- Orders explorer and analysis report
- CSV export option

## Tools and technologies

- Python
- Pandas and NumPy
- Matplotlib / Seaborn
- HTML, CSS and JavaScript for the interactive dashboard
- CSV for the datasets

## Project structure

```text
E-Commerce-Sales-Analysis/
├── index.html
├── dataset.csv
├── cleaned_dataset.csv
├── generate_data.py
├── analysis.py
├── requirements.txt
├── README.md
└── charts/
    ├── 1_monthly_sales_trend.png
    ├── 2_category_revenue.png
    ├── 3_top_10_products.png
    ├── 4_city_sales.png
    └── 5_quantity_vs_revenue.png
```

## Run the Python analysis

1. Install Python 3.
2. Open a terminal in the project folder.
3. Install the required packages:

```bash
pip install -r requirements.txt
```

4. Run the analysis:

```bash
python analysis.py
```

## Open the dashboard

Open `index.html` in Google Chrome. If the dashboard uses local fetch requests, start a local server from the project folder:

```bash
python -m http.server 8000
```

Then visit http://localhost:8000/index.html.

## Key learning outcomes

- Cleaning and validating tabular data
- Calculating sales KPIs
- Grouping and aggregating data by month, product, category, and city
- Communicating trends through charts
- Turning analysis into business observations

## Disclaimer

This is an educational portfolio project using synthetic/sample data. Dashboard metrics and business observations should not be interpreted as real-world company performance.
