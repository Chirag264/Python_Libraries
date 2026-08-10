r"""
===============================================================================
MATPLOTLIB COMPLETE JOURNEY: 06_Pie_Chart.py
===============================================================================
Lesson 6: Creating Pie Charts (plt.pie, autopct, explode)
===============================================================================

1. TOPIC NAME:
   Pie Charts (`plt.pie()`, `autopct`, `explode`, `colors`, `startangle`)

2. SIMPLE EXPLANATION:
   A pie chart represents proportional parts of a whole as circular slices. 
   We pass numerical quantities to `plt.pie(values, labels=categories)`. 
   `autopct='%1.1f%%'` displays percentage figures on slices, and `explode` pops out specific slices.

3. WHY DO WE USE IT?
   Pie charts show market share, budget distribution, or demographic percentages at a glance.

4. REAL-LIFE EXAMPLE:
   Showing how a $1,000 monthly personal budget is divided into Rent, Food, Utilities, and Savings.

5. SYNTAX:
   plt.pie(values, labels=categories, autopct='%1.1f%%', explode=[0.1, 0, 0], colors=['r', 'g', 'b'])

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Dataset: Monthly Expense Breakdown
categories = ['Rent', 'Food', 'Utilities', 'Entertainment']
expenses = [1200, 400, 200, 200]

# Highlight 'Rent' slice by popping it out slightly (explode)
explode_pattern = [0.1, 0, 0, 0]
slice_colors = ['gold', 'lightskyblue', 'lightgreen', 'pink']

plt.figure(figsize=(6, 6))
plt.pie(expenses, labels=categories, autopct='%1.1f%%', explode=explode_pattern, colors=slice_colors, startangle=140)

plt.title("Monthly Expense Distribution")

plt.savefig("06_pie_chart.png")
plt.close()

print("Pie chart saved as '06_pie_chart.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `expenses` & `categories`: Numerical slice sizes and slice text labels.
   - `autopct='%1.1f%%'`: Formats slice percentage text to 1 decimal place (e.g. `60.0%`).
   - `explode=[0.1, 0, 0, 0]`: Separates the 1st slice (`Rent`) outwards by 10% radius distance.
   - `startangle=140`: Rotates start angle of first slice for visual balance.

8. SHOW THE OUTPUT:
   Pie chart saved as '06_pie_chart.png'!

9. EXPLAIN THE OUTPUT:
   The pie chart displays Rent as the dominant slice (60.0%) popped out, followed by Food (20.0%), Utilities (10.0%), and Entertainment (10.0%).

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Pie chart for mobile OS share: ['Android', 'iOS'], [70, 30].
    plt.figure()
    plt.pie([70, 30], labels=['Android', 'iOS'], autopct='%1.0f%%')
    plt.savefig("os_share.png")
    plt.close()
    print("Practice pie chart saved!")

11. ONE SMALL CHALLENGE:
    Create a pie chart showing market share of 3 web browsers with custom slice colors.

12. COMMON MISTAKE:
    Using pie charts for datasets with more than 6-7 categories, making slices tiny and impossible to read (use a bar chart instead!).

13. ONE INTERVIEW QUESTION:
    Question: What does `autopct='%1.1f%%'` mean in `plt.pie()`?
    Answer: It is a string formatting specifier that automatically computes and displays percentage values on each slice rounded to 1 decimal place.

14. SUMMARY:
   `plt.pie()` visualizes proportional percentage distributions of a whole with options like `autopct` and `explode`.
"""
