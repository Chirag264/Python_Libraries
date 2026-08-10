r"""
===============================================================================
MATPLOTLIB COMPLETE JOURNEY: 14_Grid.py
===============================================================================
Lesson 14: Enabling & Styling Gridlines (plt.grid)
===============================================================================

1. TOPIC NAME:
   Chart Gridlines (`plt.grid()`, `linestyle`, `alpha`, `color`)

2. SIMPLE EXPLANATION:
   Gridlines are background reference lines that help readers trace data values 
   precisely back to the X and Y axes. 
   We enable gridlines using `plt.grid(True)`. We customize grid line styles 
   using `linestyle='--'`, `alpha=0.5` (transparency), and `color='gray'`.

3. WHY DO WE USE IT?
   Without gridlines, it is difficult to estimate exact coordinate values for points in the middle of a chart.

4. REAL-LIFE EXAMPLE:
   Using graph paper with grid squares instead of plain unlined white paper.

5. SYNTAX:
   plt.grid(True, linestyle='--', alpha=0.6, color='gray')
   plt.grid(axis='y')  # Horizontal gridlines only

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [15, 28, 22, 36, 42]

plt.figure(figsize=(7, 4))
plt.plot(x, y, color='indigo', marker='o', linewidth=2)

plt.title("Sales Trend with Custom Gridlines")
plt.xlabel("Month")
plt.ylabel("Revenue ($1000s)")

# Enable styled dashed gridlines
plt.grid(True, linestyle='--', alpha=0.5, color='gray')

plt.savefig("14_gridlines.png", bbox_inches='tight')
plt.close()

print("Gridlines chart saved as '14_gridlines.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `plt.grid(True)`: Turns on background gridlines.
   - `linestyle='--'`: Uses dashed grid lines instead of solid lines.
   - `alpha=0.5`: Sets 50% transparency so gridlines stay subtle behind data lines.
   - `color='gray'`: Colors gridlines soft gray.

8. SHOW THE OUTPUT:
   Gridlines chart saved as '14_gridlines.png'!

9. EXPLAIN THE OUTPUT:
   The subtle dashed gray gridlines make it easy to estimate exact coordinate values without cluttering the plot.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Enable horizontal Y-axis gridlines only.
    plt.figure()
    plt.bar(['A', 'B'], [10, 20])
    plt.grid(axis='y', linestyle=':')
    plt.savefig("horizontal_grid.png")
    plt.close()
    print("Practice horizontal grid saved!")

11. ONE SMALL CHALLENGE:
    Enable major and minor gridlines using `plt.minorticks_on()` and `plt.grid(which='both')`.

12. COMMON MISTAKE:
    Making gridlines too thick or dark (`alpha=1.0`, `linewidth=2`), which overpowers the actual data chart.

13. ONE INTERVIEW QUESTION:
    Question: How do you show gridlines for the Y-axis only in Matplotlib?
    Answer: By passing `axis='y'` to `plt.grid(axis='y')`.

14. SUMMARY:
   `plt.grid()` adds background reference lines to improve data value readability.
"""
