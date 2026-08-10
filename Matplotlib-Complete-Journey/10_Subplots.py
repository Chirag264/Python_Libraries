r"""
===============================================================================
MATPLOTLIB COMPLETE JOURNEY: 10_Subplots.py
===============================================================================
Lesson 10: Multi-Chart Layouts with Subplots (plt.subplots)
===============================================================================

1. TOPIC NAME:
   Multi-Chart Layouts (`plt.subplots(rows, cols)`, `ax[row, col]`)

2. SIMPLE EXPLANATION:
   Subplots allow us to display multiple individual charts inside a single figure grid. 
   We use `fig, axes = plt.subplots(rows, cols)`. 
   `fig` represents the overall window frame, while `axes` is an array of individual chart panels.

3. WHY DO WE USE IT?
   Subplots let us compare different charts side-by-side (e.g. line chart next to a bar chart) 
   without creating separate image files.

4. REAL-LIFE EXAMPLE:
   A dashboard displaying 4 small panels: Sales Trend (line), Category Share (pie), Revenue Distribution (hist), and Regional Performance (bar).

5. SYNTAX:
   fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(10, 4))
   axes[0].plot(x, y)
   axes[1].bar(cats, vals)

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Datasets
x_days = [1, 2, 3, 4]
y_sales = [10, 20, 15, 30]
categories = ['A', 'B', 'C']
cat_values = [40, 70, 50]

# Create 1 row by 2 columns subplot layout
fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(10, 4))

# Chart 1: Line plot on left panel (axes[0])
axes[0].plot(x_days, y_sales, color='blue', marker='o')
axes[0].set_title("Sales Trend (Line)")
axes[0].set_xlabel("Day")
axes[0].set_ylabel("Sales ($)")

# Chart 2: Bar chart on right panel (axes[1])
axes[1].bar(categories, cat_values, color='green')
axes[1].set_title("Category Totals (Bar)")
axes[1].set_xlabel("Category")
axes[1].set_ylabel("Total")

plt.tight_layout()  # Adjusts spacing to prevent title/label overlap
plt.savefig("10_subplots.png")
plt.close()

print("Subplots layout saved as '10_subplots.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `plt.subplots(nrows=1, ncols=2, figsize=(10, 4))`: Creates a figure containing 1 row and 2 side-by-side chart panels (`axes[0]` and `axes[1]`).
   - `axes[0].plot(...)` & `axes[1].bar(...)`: Plots line chart on left panel and bar chart on right panel.
   - `axes[0].set_title(...)`: Uses `set_title()`, `set_xlabel()`, and `set_ylabel()` methods on subplot axis objects.
   - `plt.tight_layout()`: Automatically adjusts padding between subplots to prevent text overlapping.

8. SHOW THE OUTPUT:
   Subplots layout saved as '10_subplots.png'!

9. EXPLAIN THE OUTPUT:
   The exported image contains a clean 1x2 dashboard grid displaying a line chart on the left and a bar chart on the right.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Create 2x1 vertical subplots stack.
    fig, ax = plt.subplots(2, 1, figsize=(6, 6))
    ax[0].plot([1, 2], [5, 10])
    ax[1].scatter([1, 2], [5, 10])
    plt.tight_layout()
    plt.savefig("vertical_subplots.png")
    plt.close()
    print("Practice vertical subplots saved!")

11. ONE SMALL CHALLENGE:
    Create a 2x2 grid of 4 subplots showing 4 different chart types.

12. COMMON MISTAKE:
    Using `plt.title()` instead of `ax.set_title()` when working with subplot `ax` objects.

13. ONE INTERVIEW QUESTION:
    Question: What does `plt.tight_layout()` do in Matplotlib?
    Answer: `plt.tight_layout()` automatically adjusts subplot margins, axis labels, and titles so they do not overlap with adjacent subplots.

14. SUMMARY:
   `plt.subplots(rows, cols)` creates organized multi-chart grid dashboards.
"""
