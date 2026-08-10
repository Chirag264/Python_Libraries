r"""
===============================================================================
MATPLOTLIB COMPLETE JOURNEY: 16_Real_Dataset.py
===============================================================================
Lesson 16: Complete Exploratory Visualization on a Dataset
===============================================================================

1. TOPIC NAME:
   Exploratory Data Visualization Pipeline (Monthly Company Sales Dashboard)

2. SIMPLE EXPLANATION:
   In this lesson, we build a multi-chart visualization dashboard on a company sales 
   dataset. We visualize monthly sales trends (line chart), regional revenue comparisons 
   (bar chart), product category market share (pie chart), and order size distribution (histogram).

3. WHY DO WE USE IT?
   Combining multiple chart types in a unified exploratory data analysis (EDA) dashboard 
   provides complete visibility into business performance.

4. REAL-LIFE EXAMPLE:
   An executive monthly performance deck summarizing revenue growth, regional sales, product shares, and order distributions.

5. SYNTAX:
   Combined Matplotlib pipeline using `subplots`, `plot`, `bar`, `pie`, `hist`, and `savefig`.

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

# Synthetic Monthly Sales Dataset
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
monthly_revenue = [45, 52, 60, 58, 65, 72]  # in $1000s
regions = ['North', 'South', 'East', 'West']
regional_sales = [120, 95, 80, 110]
categories = ['Tech', 'Home', 'Apparel']
category_shares = [55, 25, 20]
rng = np.random.default_rng(seed=42)
order_sizes = rng.normal(loc=150, scale=30, size=150)

# Create 2x2 Subplot Dashboard Grid
fig, axes = plt.subplots(2, 2, figsize=(11, 8))

# Panel 1: Monthly Revenue Trend (Line)
axes[0, 0].plot(months, monthly_revenue, color='royalblue', marker='o', linewidth=2)
axes[0, 0].set_title("1. Monthly Revenue Trend ($1000s)")
axes[0, 0].set_ylabel("Revenue ($k)")
axes[0, 0].grid(True, linestyle='--', alpha=0.5)

# Panel 2: Regional Sales Comparison (Bar)
axes[0, 1].bar(regions, regional_sales, color=['teal', 'coral', 'gold', 'purple'])
axes[0, 1].set_title("2. Regional Sales Total ($1000s)")
axes[0, 1].set_ylabel("Sales ($k)")

# Panel 3: Category Market Share (Pie)
axes[1, 0].pie(category_shares, labels=categories, autopct='%1.0f%%', colors=['skyblue', 'lightgreen', 'pink'], startangle=90)
axes[1, 0].set_title("3. Product Category Share (%)")

# Panel 4: Order Size Distribution (Histogram)
axes[1, 1].hist(order_sizes, bins=8, color='mediumpurple', edgecolor='black')
axes[1, 1].set_title("4. Order Size Distribution ($)")
axes[1, 1].set_xlabel("Order Amount ($)")
axes[1, 1].set_ylabel("Frequency")

plt.suptitle("Executive Company Sales EDA Dashboard 2026", fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()

plt.savefig("16_sales_eda_dashboard.png", bbox_inches='tight')
plt.close()

print("Executive EDA Sales Dashboard saved as '16_sales_eda_dashboard.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `fig, axes = plt.subplots(2, 2, figsize=(11, 8))`: Initializes a 2x2 dashboard grid containing 4 chart panels.
   - `axes[0, 0].plot(...)`: Draws monthly revenue line chart on top-left panel.
   - `axes[0, 1].bar(...)`: Draws regional bar chart on top-right panel.
   - `axes[1, 0].pie(...)`: Draws category pie chart on bottom-left panel.
   - `axes[1, 1].hist(...)`: Draws order size histogram on bottom-right panel.
   - `plt.suptitle(...)`: Sets main overarching dashboard header.

8. SHOW THE OUTPUT:
   Executive EDA Sales Dashboard saved as '16_sales_eda_dashboard.png'!

9. EXPLAIN THE OUTPUT:
   The exported dashboard image cleanly presents 4 distinct visualizations providing a 360-degree overview of company performance.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Add gridlines to Panel 4 histogram.
    axes[1, 1].grid(True, linestyle=':')

11. ONE SMALL CHALLENGE:
    Export the dashboard image with 300 DPI resolution using `plt.savefig("dashboard_300dpi.png", dpi=300)`.

12. COMMON MISTAKE:
    Indexing 2D subplots incorrectly (writing `axes[0]` instead of `axes[0, 0]` for a 2x2 grid).

13. ONE INTERVIEW QUESTION:
    Question: How do you add an overarching main title to a multi-panel subplot dashboard in Matplotlib?
    Answer: By using `plt.suptitle("Main Title", fontsize=16)`.

14. SUMMARY:
   Combining line, bar, pie, and histogram charts in a 2x2 subplot grid creates comprehensive EDA dashboards.
"""
