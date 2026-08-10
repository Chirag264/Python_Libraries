r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 24_Data_Visualization.py
===============================================================================
Lesson 24: Built-in Data Visualization (.plot, bar, hist, line)
===============================================================================

1. TOPIC NAME:
   Built-in Data Visualization (`df.plot()`, `kind='line'|'bar'|'hist'`)

2. SIMPLE EXPLANATION:
   Pandas integrates directly with Matplotlib to allow plotting data charts 
   directly from Series or DataFrames using `.plot()`. 
   We can create line charts (`kind='line'`), bar charts (`kind='bar'`), or histograms (`kind='hist'`) 
   in a single line of code.

3. WHY DO WE USE IT?
   Visualization helps us spot patterns, trends, and distributions instantly 
   without reading raw numbers in tables.

4. REAL-LIFE EXAMPLE:
   Plotting monthly revenue trends as a line chart to see if sales are growing or falling.

5. SYNTAX:
   df.plot(kind='line', x='Col_X', y='Col_Y', title='My Chart')
   df['Col'].plot(kind='bar')
   df['Col'].plot(kind='hist')

6. ONE EASY PROGRAM:
"""

import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend to prevent GUI popups
import matplotlib.pyplot as plt

# Monthly Revenue Dataset
data = {
    'Month': ['Jan', 'Feb', 'Mar', 'Apr'],
    'Revenue': [10000, 15000, 12000, 18000]
}
df = pd.DataFrame(data)

print("Monthly Sales Dataset:\n", df)

# 1. Bar Chart Plotting
fig, ax = plt.subplots(figsize=(6, 4))
df.plot(kind='bar', x='Month', y='Revenue', color='skyblue', legend=False, ax=ax)
ax.set_title("Monthly Revenue Summary")
ax.set_ylabel("Revenue ($)")

# Save plot image to disk instead of GUI popup
plt.savefig("monthly_sales_chart.png")
plt.close()

print("\nChart saved successfully as 'monthly_sales_chart.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `matplotlib.use('Agg')`: Configures Matplotlib to render graphics in memory without opening a GUI window.
   - `df.plot(kind='bar', x='Month', y='Revenue', ...)`: Generates a bar chart using `'Month'` on X-axis and `'Revenue'` on Y-axis.
   - `plt.savefig("monthly_sales_chart.png")`: Exports generated chart to PNG image file.

8. SHOW THE OUTPUT:
   Monthly Sales Dataset:
     Month  Revenue
   0   Jan    10000
   1   Feb    15000
   2   Mar    12000
   3   Apr    18000

   Chart saved successfully as 'monthly_sales_chart.png'!

9. EXPLAIN THE OUTPUT:
   Pandas extracted the data and generated a bar chart visualization saved as a PNG image file.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Plot a histogram distribution of revenue values.
    df['Revenue'].plot(kind='hist', bins=5)
    plt.savefig("revenue_hist.png")
    plt.close()
    print("Histogram saved as 'revenue_hist.png'")

11. ONE SMALL CHALLENGE:
    Create a line plot showing temperature trends over 7 days using `kind='line'`.

12. COMMON MISTAKE:
    Forgetting to import `matplotlib.pyplot as plt` or forgetting `plt.close()` when generating multiple plots in a script.

13. ONE INTERVIEW QUESTION:
    Question: Which library powers the underlying plotting engine inside Pandas `.plot()`?
    Answer: Matplotlib.

14. SUMMARY:
   `df.plot()` provides quick visualization tools (`line`, `bar`, `hist`) directly from DataFrames.
"""
