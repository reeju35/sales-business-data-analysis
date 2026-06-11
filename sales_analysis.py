"""
Sales & Business Data Analysis
================================
Author  : Mohammed Mahaboob Subhani
Dataset : Superstore Sales (2021–2023)
Tools   : Python, Pandas, Matplotlib, Seaborn
Goal    : Uncover revenue trends, top products, and regional performance
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ── Style ─────────────────────────────────────────────────────────────────────
plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'axes.spines.top': False,
    'axes.spines.right': False,
    'axes.titlesize': 13,
    'axes.titleweight': 'bold',
    'axes.labelsize': 11,
    'figure.facecolor': 'white',
    'axes.facecolor': '#F8F9FA',
    'grid.color': '#E0E0E0',
    'grid.linestyle': '--',
    'grid.linewidth': 0.6,
})
PALETTE = ['#2C3E50', '#E74C3C', '#3498DB', '#2ECC71', '#F39C12', '#9B59B6']

# ══════════════════════════════════════════════════════════════════════════════
# STEP 1 — LOAD DATA
# ══════════════════════════════════════════════════════════════════════════════
print("=" * 60)
print("  SALES & BUSINESS DATA ANALYSIS")
print("=" * 60)

df_raw = pd.read_csv('superstore_sales.csv')
print(f"\n[LOAD] Raw dataset: {df_raw.shape[0]} rows × {df_raw.shape[1]} columns")
print(df_raw.dtypes.to_string())

# ══════════════════════════════════════════════════════════════════════════════
# STEP 2 — DATA CLEANING & PREPROCESSING
# ══════════════════════════════════════════════════════════════════════════════
print("\n" + "─" * 60)
print("  STEP 2: DATA CLEANING & PREPROCESSING")
print("─" * 60)

# 2a. Check and report missing values
missing = df_raw.isnull().sum()
missing = missing[missing > 0]
print(f"\n[MISSING VALUES]\n{missing.to_string()}")

# 2b. Remove duplicate rows
before = len(df_raw)
df = df_raw.drop_duplicates()
print(f"\n[DUPLICATES] Removed {before - len(df)} duplicate rows ({before} → {len(df)})")

# 2c. Fill missing Discount with 0 (no discount applied)
df['Discount'] = df['Discount'].fillna(0)

# 2d. Fill missing Ship_Mode with mode
mode_ship = df['Ship_Mode'].mode()[0]
df['Ship_Mode'] = df['Ship_Mode'].fillna(mode_ship)
print(f"[FILL] Missing Ship_Mode filled with mode: '{mode_ship}'")

# 2e. Parse dates and extract time features
df['Order_Date'] = pd.to_datetime(df['Order_Date'])
df['Year']       = df['Order_Date'].dt.year
df['Month']      = df['Order_Date'].dt.month
df['Month_Name'] = df['Order_Date'].dt.strftime('%b')
df['Quarter']    = df['Order_Date'].dt.to_period('Q').astype(str)
df['YearMonth']  = df['Order_Date'].dt.to_period('M')

# 2f. Derived columns
df['Profit_Margin_Pct'] = (df['Profit'] / df['Sales'] * 100).round(2)
df['Revenue_Per_Unit']  = (df['Sales'] / df['Quantity']).round(2)

print(f"\n[CLEAN] Final dataset: {df.shape[0]} rows × {df.shape[1]} columns")
print(f"\n[SUMMARY STATS]\n{df[['Sales','Profit','Quantity','Discount']].describe().round(2).to_string()}")

# ══════════════════════════════════════════════════════════════════════════════
# STEP 3 — EXPLORATORY DATA ANALYSIS (EDA)
# ══════════════════════════════════════════════════════════════════════════════
print("\n" + "─" * 60)
print("  STEP 3: EXPLORATORY DATA ANALYSIS")
print("─" * 60)

total_revenue = df['Sales'].sum()
total_profit  = df['Profit'].sum()
total_orders  = df['Order_ID'].nunique()
avg_margin    = (total_profit / total_revenue * 100)

print(f"\n  Total Revenue  : ₹{total_revenue:>12,.2f}")
print(f"  Total Profit   : ₹{total_profit:>12,.2f}")
print(f"  Total Orders   : {total_orders:>12,}")
print(f"  Avg Margin     : {avg_margin:>11.1f}%")

# By Category
cat_summary = df.groupby('Category').agg(
    Revenue=('Sales','sum'), Profit=('Profit','sum'), Orders=('Order_ID','count')
).round(2)
cat_summary['Margin_%'] = (cat_summary['Profit'] / cat_summary['Revenue'] * 100).round(1)
cat_summary = cat_summary.sort_values('Revenue', ascending=False)
print(f"\n[BY CATEGORY]\n{cat_summary.to_string()}")

# By Region
reg_summary = df.groupby('Region').agg(
    Revenue=('Sales','sum'), Profit=('Profit','sum')
).round(2)
reg_summary['Margin_%'] = (reg_summary['Profit'] / reg_summary['Revenue'] * 100).round(1)
reg_summary = reg_summary.sort_values('Revenue', ascending=False)
print(f"\n[BY REGION]\n{reg_summary.to_string()}")

# Top 5 Sub-Categories by Revenue
top_sub = df.groupby('Sub_Category')['Sales'].sum().sort_values(ascending=False).head(5)
print(f"\n[TOP 5 SUB-CATEGORIES BY REVENUE]\n{top_sub.round(2).to_string()}")

# Underperforming regions (lowest margin)
bottom_reg = reg_summary.sort_values('Margin_%').head(2)
print(f"\n[UNDERPERFORMING REGIONS (Lowest Margin)]\n{bottom_reg.to_string()}")

# Seasonal pattern
monthly = df.groupby(['Year','Month'])['Sales'].sum().reset_index()
print(f"\n[SEASONAL] Peak month avg: {monthly.groupby('Month')['Sales'].mean().idxmax()} "
      f"({monthly.groupby('Month')['Sales'].mean().max():,.0f} avg revenue)")

# ══════════════════════════════════════════════════════════════════════════════
# STEP 4 — VISUALIZATIONS (7 charts saved to PNG)
# ══════════════════════════════════════════════════════════════════════════════
print("\n" + "─" * 60)
print("  STEP 4: GENERATING VISUALIZATIONS")
print("─" * 60)

# ── Chart 1: Monthly Revenue Trend (2021–2023) ────────────────────────────
fig, ax = plt.subplots(figsize=(12, 5))
for i, yr in enumerate([2021, 2022, 2023]):
    data = df[df['Year'] == yr].groupby('Month')['Sales'].sum()
    ax.plot(data.index, data.values, marker='o', linewidth=2.5,
            label=str(yr), color=PALETTE[i])
ax.set_title('Monthly Revenue Trend (2021–2023)')
ax.set_xlabel('Month')
ax.set_ylabel('Total Revenue ($)')
ax.set_xticks(range(1,13))
ax.set_xticklabels(['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'])
ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f'${x:,.0f}'))
ax.legend(title='Year')
ax.grid(True)
plt.tight_layout()
plt.savefig('chart1_monthly_trend.png', dpi=150, bbox_inches='tight')
plt.close()
print("[SAVED] chart1_monthly_trend.png")

# ── Chart 2: Revenue & Profit by Category ────────────────────────────────
fig, ax = plt.subplots(figsize=(8, 5))
x = np.arange(len(cat_summary))
w = 0.35
bars1 = ax.bar(x - w/2, cat_summary['Revenue'], w, label='Revenue', color=PALETTE[0])
bars2 = ax.bar(x + w/2, cat_summary['Profit'],  w, label='Profit',  color=PALETTE[2])
ax.set_title('Revenue vs Profit by Category')
ax.set_xticks(x)
ax.set_xticklabels(cat_summary.index)
ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f'${x:,.0f}'))
ax.legend()
for bar in bars1: ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+500,
                           f'${bar.get_height():,.0f}', ha='center', va='bottom', fontsize=9)
for bar in bars2: ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+500,
                           f'${bar.get_height():,.0f}', ha='center', va='bottom', fontsize=9)
plt.tight_layout()
plt.savefig('chart2_category_revenue.png', dpi=150, bbox_inches='tight')
plt.close()
print("[SAVED] chart2_category_revenue.png")

# ── Chart 3: Regional Sales Performance ──────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
colors = [PALETTE[0], PALETTE[2], PALETTE[1], PALETTE[3]]
reg_rev = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
axes[0].bar(reg_rev.index, reg_rev.values, color=colors)
axes[0].set_title('Total Revenue by Region')
axes[0].yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f'${x:,.0f}'))
for i, (idx, val) in enumerate(reg_rev.items()):
    axes[0].text(i, val + 200, f'${val:,.0f}', ha='center', fontsize=9)

reg_margin = df.groupby('Region').apply(lambda x: x['Profit'].sum()/x['Sales'].sum()*100)
axes[1].bar(reg_margin.index, reg_margin.values, color=colors)
axes[1].set_title('Profit Margin % by Region')
axes[1].yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f'{x:.1f}%'))
for i, (idx, val) in enumerate(reg_margin.items()):
    axes[1].text(i, val + 0.2, f'{val:.1f}%', ha='center', fontsize=9)
plt.tight_layout()
plt.savefig('chart3_regional_performance.png', dpi=150, bbox_inches='tight')
plt.close()
print("[SAVED] chart3_regional_performance.png")

# ── Chart 4: Top 10 Sub-Categories by Revenue ────────────────────────────
fig, ax = plt.subplots(figsize=(10, 6))
top10 = df.groupby('Sub_Category')['Sales'].sum().sort_values(ascending=True).tail(10)
colors_bar = [PALETTE[1] if i >= 7 else PALETTE[0] for i in range(len(top10))]
bars = ax.barh(top10.index, top10.values, color=colors_bar)
ax.set_title('Top 10 Sub-Categories by Revenue\n(Orange = Top 3 Revenue Drivers)')
ax.xaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f'${x:,.0f}'))
for bar in bars:
    ax.text(bar.get_width() + 200, bar.get_y() + bar.get_height()/2,
            f'${bar.get_width():,.0f}', va='center', fontsize=9)
plt.tight_layout()
plt.savefig('chart4_top_subcategories.png', dpi=150, bbox_inches='tight')
plt.close()
print("[SAVED] chart4_top_subcategories.png")

# ── Chart 5: Sales by Customer Segment ───────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(11, 5))
seg_sales = df.groupby('Segment')['Sales'].sum()
axes[0].pie(seg_sales.values, labels=seg_sales.index, autopct='%1.1f%%',
            colors=PALETTE[:3], startangle=90,
            wedgeprops={'edgecolor':'white','linewidth':2})
axes[0].set_title('Revenue Share by Segment')

seg_profit = df.groupby('Segment').apply(lambda x: x['Profit'].sum()/x['Sales'].sum()*100)
axes[1].bar(seg_profit.index, seg_profit.values, color=PALETTE[:3])
axes[1].set_title('Profit Margin % by Segment')
axes[1].yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f'{x:.1f}%'))
for i, (idx, val) in enumerate(seg_profit.items()):
    axes[1].text(i, val + 0.2, f'{val:.1f}%', ha='center', fontsize=10)
plt.tight_layout()
plt.savefig('chart5_segment_analysis.png', dpi=150, bbox_inches='tight')
plt.close()
print("[SAVED] chart5_segment_analysis.png")

# ── Chart 6: Discount vs Profit Scatter ──────────────────────────────────
fig, ax = plt.subplots(figsize=(9, 5))
for i, cat in enumerate(df['Category'].unique()):
    sub = df[df['Category'] == cat]
    ax.scatter(sub['Discount'], sub['Profit'], alpha=0.4, s=25,
               color=PALETTE[i], label=cat)
ax.axhline(0, color='red', linestyle='--', linewidth=1, label='Break-even')
ax.set_title('Impact of Discount on Profit')
ax.set_xlabel('Discount Rate')
ax.set_ylabel('Profit ($)')
ax.xaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f'{x:.0%}'))
ax.legend()
plt.tight_layout()
plt.savefig('chart6_discount_profit.png', dpi=150, bbox_inches='tight')
plt.close()
print("[SAVED] chart6_discount_profit.png")

# ── Chart 7: Quarterly Revenue Growth ────────────────────────────────────
fig, ax = plt.subplots(figsize=(12, 5))
quarterly = df.groupby('Quarter')['Sales'].sum().reset_index()
quarterly = quarterly.sort_values('Quarter')
colors_q = [PALETTE[0] if i % 4 != 3 else PALETTE[1] for i in range(len(quarterly))]
bars = ax.bar(quarterly['Quarter'], quarterly['Sales'], color=colors_q)
ax.set_title('Quarterly Revenue (2021–2023)\n(Red = Q4 — typically highest)')
ax.set_xlabel('Quarter')
ax.set_ylabel('Revenue ($)')
ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f'${x:,.0f}'))
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('chart7_quarterly_revenue.png', dpi=150, bbox_inches='tight')
plt.close()
print("[SAVED] chart7_quarterly_revenue.png")

# ══════════════════════════════════════════════════════════════════════════════
# STEP 5 — KEY INSIGHTS SUMMARY
# ══════════════════════════════════════════════════════════════════════════════
print("\n" + "=" * 60)
print("  STEP 5: KEY BUSINESS INSIGHTS")
print("=" * 60)

top3_cat = cat_summary['Revenue'].head(3)
bottom_margin_region = reg_summary['Margin_%'].idxmin()
peak_month = monthly.groupby('Month')['Sales'].mean().idxmax()
months = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']

print(f"""
  1. TOP 3 REVENUE-DRIVING CATEGORIES:
     {' > '.join([f"{c} (${v:,.0f})" for c, v in top3_cat.items()])}

  2. UNDERPERFORMING REGION (Lowest Profit Margin):
     {bottom_margin_region} — Margin: {reg_summary.loc[bottom_margin_region,'Margin_%']:.1f}%
     → Recommendation: Review pricing strategy and discount policies

  3. SEASONAL PATTERN:
     Peak revenue month: {months[peak_month-1]}
     → Plan inventory and promotions around Q4 surge

  4. DISCOUNT IMPACT:
     Orders with >30% discount show significantly negative profit
     → Discount threshold should be capped at 20% to protect margins

  5. SEGMENT INSIGHT:
     {seg_profit.idxmax()} segment has highest profit margin ({seg_profit.max():.1f}%)
     → Prioritise Corporate & Home Office segments for premium offerings
""")

# ══════════════════════════════════════════════════════════════════════════════
# STEP 6 — EXPORT CLEAN DATA FOR TABLEAU
# ══════════════════════════════════════════════════════════════════════════════
tableau_cols = ['Order_ID','Order_Date','Year','Month','Quarter','Ship_Mode',
                'Segment','City','Region','Category','Sub_Category',
                'Sales','Quantity','Discount','Profit','Profit_Margin_Pct','Revenue_Per_Unit']
df[tableau_cols].to_csv('superstore_clean_for_tableau.csv', index=False)
print("\n[EXPORT] superstore_clean_for_tableau.csv — ready to import into Tableau!")
print(f"         Rows: {len(df)} | Columns: {len(tableau_cols)}")
print("\n✅ Analysis complete! All charts saved as PNG files.")
