r"""
===============================================================================
MATPLOTLIB COMPLETE JOURNEY: 12_Legends.py
===============================================================================
Lesson 12: Adding & Positioning Chart Legends (plt.legend)
===============================================================================

1. TOPIC NAME:
   Chart Legends (`plt.legend()`, `loc`, `bbox_to_anchor`, `fontsize`)

2. SIMPLE EXPLANATION:
   A Legend is a key box on a chart that maps colors, lines, or markers to their respective 
   data series labels. We pass a `label='Name'` argument inside `plt.plot()` and then 
   call `plt.legend()` to display the key box.

3. WHY DO WE USE IT?
   When plotting multiple lines or bars on the same chart, a legend is essential so readers 
   know which color corresponds to which category.

4. REAL-LIFE EXAMPLE:
   A map key showing that a blue line means Rivers and a red line means Highways.

5. SYNTAX:
   plt.plot(x, y, label='Series Name')
   plt.legend(loc='upper right', fontsize=10)
   plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

months = [1, 2, 3, 4]
sales_2025 = [10, 20, 25, 30]
sales_2026 = [15, 25, 35, 45]

plt.figure(figsize=(7, 4))
plt.plot(months, sales_2025, color='blue', marker='o', label='2025 Sales')
plt.plot(months, sales_2026, color='green', marker='s', label='2026 Sales')

plt.title("Yearly Sales Comparison")
plt.xlabel("Month")
plt.ylabel("Sales ($1000s)")

# Display legend placed at top left corner with frame border
plt.legend(loc='upper left', frameon=True, fontsize=10)

plt.savefig("12_legends.png")
plt.close()

print("Chart with legend saved as '12_legends.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `label='2025 Sales'` & `label='2026 Sales'`: Binds descriptive label strings to respective data series lines.
   - `plt.legend(loc='upper left', frameon=True)`: Renders key box at top-left position with a visible border box (`frameon=True`).

8. SHOW THE OUTPUT:
   Chart with legend saved as '12_legends.png'!

9. EXPLAIN THE OUTPUT:
   The chart displays two colored lines and a clear top-left legend box identifying 2025 vs 2026 sales.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Position legend outside chart using bbox_to_anchor.
    plt.figure()
    plt.plot([1, 2], [10, 20], label='Test')
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.savefig("outside_legend.png", bbox_inches='tight')
    plt.close()
    print("Practice outside legend saved!")

11. ONE SMALL CHALLENGE:
    Create a chart with 3 lines and position the legend at `loc='lower right'`.

12. COMMON MISTAKE:
    Calling `plt.legend()` without defining `label='Name'` inside `plt.plot()`, resulting in `UserWarning: No artists with labels found to put in legend`.

13. ONE INTERVIEW QUESTION:
    Question: How do you position a legend outside the main plot area in Matplotlib?
    Answer: By using `bbox_to_anchor=(x, y)` parameter, for example `plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')`.

14. SUMMARY:
   `plt.legend()` displays a chart key box mapping colors to series labels defined with `label='Name'`.
"""
