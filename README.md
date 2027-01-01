# E-Commerce Sales Performance Analysis

Analysis of one year (2026) of online orders to find sales trends, customer behaviour,
top products and business opportunities.

**Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn

> **About the data:** the dataset is **synthetic**, created by `generate_data.py`. Patterns such as
> the festive-season rise and larger metro sales were designed into it. This project demonstrates
> an analysis workflow; the findings do not describe a real company or market.

## How to run
Requires Python 3.12 or newer.
```bash
pip install -r requirements.txt
python analysis.py
```
`dataset.csv` is included. Run `python generate_data.py` only to recreate it.

## Project structure
| File | Purpose |
|---|---|
| `dataset.csv` | Raw data: 1,230 rows with deliberate quality problems |
| `cleaned_dataset.csv` | 1,200 clean orders |
| `analysis.py` | Cleaning, analysis and charts |
| `generate_data.py` | Creates the synthetic data |
| `charts/` | Five PNG charts |

Each row is one order containing one product. Amounts are in Indian rupees (₹).

## Data cleaning
| Problem | Fix |
|---|---|
| 30 duplicate rows | Removed after standardising text |
| Extra spaces, mixed capitals, "Bangalore"/"Bengaluru" | Standardised |
| Prices stored as text such as `₹2,499` | Converted to numbers |
| Missing Quantity, Unit Price or Revenue | Recalculated using Revenue = Quantity × Unit Price |
| Missing Category | Looked up from the product name |
| Missing City | Labelled "Unknown" (not guessed) |

## Key metrics
| Total revenue | Orders | Average order value | Median order value | Units sold |
|---|---|---|---|---|
| ₹7,342,122 | 1,200 | ₹6,118 | ₹2,598 | 2,063 |

The average is far above the median because a few expensive orders pull it up.

## Findings and recommendations

**1. Two products bring in almost half the money.** Laptops and smartphones are 9.3% of orders
but 47.5% of revenue.
*Action:* keep them in stock, and test EMI offers and accessory bundles.

**2. Best-selling by units is not the same as biggest earner.** T-shirts sell the most units (234)
but give only 1.8% of revenue.
*Action:* test T-shirts in multi-buy or add-on offers.

**3. The last quarter is the strongest.** October to December delivers 36.2% of revenue.
*Action:* plan stock, delivery capacity and campaigns by September.

**4. December's peak is about order size, not order count.** December has the highest revenue
from 112 orders, while October had 151. Laptops and smartphones made up about 69% of December revenue.
*Action:* track orders and average order value alongside revenue every month.

**5. Sales are concentrated in three cities.** Mumbai, Delhi and Bengaluru give 57.2% of revenue.
Bengaluru has more orders than Delhi (217 vs 200) but less revenue.
*Action:* review Bengaluru's product mix and test premium-product promotions there.

**6. Most orders are a single unit.** 58.1% of orders have one item, and quantity barely relates to
revenue (correlation 0.06). Price matters much more.
*Action:* A/B test "frequently bought together" suggestions and measure average order value.

**7. Repeat buyers matter.** 80.4% of customers ordered more than once, producing 94.3% of revenue.
(The high repeat rate partly reflects the small simulated customer pool.)
*Action:* test a loyalty reward and compare repeat rates against a control group.

## Charts
![Monthly trend](charts/1_monthly_sales_trend.png)
![Category revenue](charts/2_category_revenue.png)
![Top products](charts/3_top_10_products.png)
![City sales](charts/4_city_sales.png)
![Quantity vs revenue](charts/5_quantity_vs_revenue.png)

## Limitations and next steps
- No cost data, so profit and margin cannot be measured.
- One year only, so seasonality cannot be confirmed across years.
- City differences are not adjusted for population or marketing spend.
- Next: add profit margins, customer segmentation (RFM) and a dashboard.
