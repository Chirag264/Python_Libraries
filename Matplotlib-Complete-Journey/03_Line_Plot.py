r"""
===============================================================================
MATPLOTLIB COMPLETE JOURNEY: 03_Line_Plot.py
===============================================================================
Lesson 3: Customizing Line Plots (color, linestyle, linewidth, marker)
===============================================================================

1. TOPIC NAME:
   Line Plot Customization (`color`, `linestyle`, `linewidth`, `marker`)

2. SIMPLE EXPLANATION:
   We can make line charts look professional by customizing their visual styling. 
   We change line colors (`color='red'`), line patterns (`linestyle='--'`), line thickness 
   (`linewidth=2`), and data point symbols (`marker='o'`).

3. WHY DO WE USE IT?
   Styling helps distinguish multiple data series on the same chart and improves 
   readability for presentations and reports.

4. REAL-LIFE EXAMPLE:
   Drawing a solid green line for 2025 revenue and a dashed red line for 2026 projected revenue.

5. SYNTAX:
   plt.plot(x, y, color='green', linestyle='--', linewidth=2, marker='o')

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Dataset: Monthly Visitors
months = [1, 2, 3, 4, 5]
website_a = [100, 150, 200, 180, 250]
website_b = [80, 120, 140, 210, 300]

plt.figure(figsize=(7, 4))

# Custom line 1: Blue solid line with circle markers
plt.plot(months, website_a, color='blue', linestyle='-', linewidth=2, marker='o', label='Website A')

# Custom line 2: Red dashed line with square markers
plt.plot(months, website_b, color='red', linestyle='--', linewidth=2, marker='s', label='Website B')

plt.title("Website Visitor Comparison")
plt.xlabel("Month")
plt.ylabel("Visitors (Thousands)")
plt.legend()

plt.savefig("03_line_customization.png")
plt.close()

print("Customized line plot generated and saved as '03_line_customization.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `color='blue'` & `color='red'`: Sets line colors.
   - `linestyle='-'` & `linestyle='--'`: Specifies solid vs dashed line patterns.
   - `linewidth=2`: Sets line thickness.
   - `marker='o'` & `marker='s'`: Adds circle and square markers at data point coordinates.
   - `plt.legend()`: Displays chart key box matching colors and labels.

8. SHOW THE OUTPUT:
   Customized line plot generated and saved as '03_line_customization.png'!

9. EXPLAIN THE OUTPUT:
   The plot displays two clearly distinguishable lines comparing Website A and B visitors.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Plot line with green color and star marker ('*').
    plt.figure()
    plt.plot([1, 2, 3], [10, 20, 30], color='green', marker='*')
    plt.savefig("star_marker.png")
    plt.close()
    print("Practice plot saved!")

11. ONE SMALL CHALLENGE:
    Create a dotted line plot using `linestyle=':'` and magenta color `color='m'`.

12. COMMON MISTAKE:
    Confusing `linestyle` shortcuts: `'-'` (solid), `'--'` (dashed), `':'` (dotted), `'-.'` (dash-dot).

13. ONE INTERVIEW QUESTION:
    Question: How do you plot multiple lines on the same Matplotlib axes?
    Answer: By calling `plt.plot()` multiple times sequentially before calling `plt.savefig()` or `plt.show()`.

14. SUMMARY:
   `color`, `linestyle`, `linewidth`, and `marker` customize the visual appearance of line plots.
"""
