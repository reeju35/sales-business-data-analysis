# 📊 Sales & Business Data Analysis

**Tools:** Python · Pandas · Matplotlib · Seaborn · Tableau  
**Dataset:** Superstore Sales (2021–2023) — 2,000 orders across 4 regions  
**Author:** Mohammed Mahaboob Subhani

---

## 🎯 Project Objective

Analyze a real-world retail sales dataset to uncover:
- Revenue trends across time, regions, and categories
- Top-performing and underperforming product segments
- Impact of discounts on profitability
- Actionable business insights for strategic decisions

---

## 📁 Project Structure

```
sales-business-data-analysis/
│
├── superstore_sales.csv               ← Raw dataset (2,015 rows with missing values & duplicates)
├── superstore_clean_for_tableau.csv   ← Cleaned dataset (Tableau-ready)
├── sales_analysis.py                  ← Full Python analysis script
│
├── charts/
│   ├── chart1_monthly_trend.png       ← Revenue trend 2021–2023
│   ├── chart2_category_revenue.png    ← Revenue vs Profit by Category
│   ├── chart3_regional_performance.png← Regional Sales & Margin
│   ├── chart4_top_subcategories.png   ← Top 10 Sub-Categories
│   ├── chart5_segment_analysis.png    ← Customer Segment Analysis
│   ├── chart6_discount_profit.png     ← Discount vs Profit Impact
│   └── chart7_quarterly_revenue.png   ← Quarterly Revenue Growth
│
└── README.md
```

---

## 🔄 Workflow

### Step 1 — Data Loading
- Loaded CSV dataset with 2,015 rows and 12 columns
- Inspected data types, structure, and initial quality

### Step 2 — Data Cleaning & Preprocessing
- **Missing values:** 20 missing `Discount` values (filled with 0), 21 missing `Ship_Mode` values (filled with mode)
- **Duplicates:** Identified and removed 15 duplicate rows (2,015 → 2,000 clean records)
- **Feature engineering:** Extracted `Year`, `Month`, `Quarter` from `Order_Date`; calculated `Profit_Margin_Pct` and `Revenue_Per_Unit`

### Step 3 — Exploratory Data Analysis (EDA)
| Metric | Value |
|---|---|
| Total Revenue | $1,993,813 |
| Total Profit | $293,302 |
| Total Orders | 2,000 |
| Average Profit Margin | 14.7% |

### Step 4 — Visualizations
7 charts covering trends, comparisons, distributions, and correlations

### Step 5 — Tableau Dashboard
Interactive dashboard with 5+ KPI cards, trend lines, category filters, and regional breakdown  
👉 **[View Live Tableau Dashboard](https://public.tableau.com)** *(link after publishing)*

---

## 💡 Key Business Insights

### 1. Top 3 Revenue-Driving Categories
| Rank | Category | Revenue | Margin |
|---|---|---|---|
| 🥇 | Technology | $1,143,128 | 17.7% |
| 🥈 | Furniture | $693,997 | 7.4% |
| 🥉 | Office Supplies | $156,688 | 25.0% |

> **Insight:** Technology drives the most revenue but Office Supplies has the highest margin — a strong upsell opportunity.

### 2. Underperforming Region
- **East region** has the lowest profit margin (14.5%)
- Recommendation: Review discount policies and pricing strategy in the East

### 3. Seasonal Pattern
- **October** is the peak revenue month
- Q4 consistently outperforms other quarters
- Recommendation: Increase inventory and run promotions before Q4 surge

### 4. Discount Impact
- Orders with **>30% discount** frequently result in negative profit
- Recommendation: Cap discounts at **20%** to protect margins

### 5. Customer Segment
- **Home Office** segment has the highest profit margin (15.2%)
- Recommendation: Focus premium product offerings on Corporate & Home Office segments

---

## 📊 Sample Charts

### Monthly Revenue Trend
![Monthly Trend](charts/chart1_monthly_trend.png)

### Revenue vs Profit by Category
![Category Revenue](charts/chart2_category_revenue.png)

### Regional Performance
![Regional](charts/chart3_regional_performance.png)

### Top Sub-Categories
![Sub-Categories](charts/chart4_top_subcategories.png)

### Discount vs Profit
![Discount Impact](charts/chart6_discount_profit.png)

---

## 🛠 How to Run

```bash
# 1. Clone the repo
git clone https://github.com/reeju35/sales-business-data-analysis.git
cd sales-business-data-analysis

# 2. Install dependencies
pip install pandas numpy matplotlib seaborn

# 3. Run the analysis
python3 sales_analysis.py

# 4. Open Tableau → Connect to superstore_clean_for_tableau.csv
```

---

## 📦 Dependencies

```
pandas
numpy
matplotlib
seaborn
```

---

## 🔗 Connect

- **GitHub:** [github.com/reeju35](https://github.com/reeju35)
- **LinkedIn:** [linkedin.com/in/mohammedmahaboob](https://www.linkedin.com/in/mohammedmahaboob/)
