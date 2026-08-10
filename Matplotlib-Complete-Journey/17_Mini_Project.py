r"""
===============================================================================
MATPLOTLIB COMPLETE JOURNEY: 17_Mini_Project.py
===============================================================================
Lesson 17: Capstone Visualization Projects (Student Performance & Stock Tracker)
===============================================================================

1. TOPIC NAME:
   Matplotlib Capstone Projects (Student Performance Dashboard & Stock Price Tracker)

2. SIMPLE EXPLANATION:
   In this final capstone lesson, we combine all Matplotlib charting techniques 
   (line plots, bar charts, custom legends, grids, subplots, and styling) into 
   two complete production-ready visualization projects.

3. WHY DO WE USE IT?
   Building complete mini projects validates your ability to turn raw data into 
   clear visual stories suitable for executive presentations and portfolio showcases.

4. REAL-LIFE EXAMPLE:
   - Project 1: School Academic Board analyzing student performance across subjects.
   - Project 2: Quantitative Stock Trader plotting stock price trends and moving averages.

5. SYNTAX:
   End-to-end visualization pipelines using `plt.subplots()`, `plt.plot()`, `plt.bar()`, `plt.savefig()`.

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

print("=================================================================")
print("  PROJECT 1: ACADEMIC STUDENT PERFORMANCE DASHBOARD")
print("=================================================================")

# Dataset: Student Grades across 3 Subjects
students = ['Alice', 'Bob', 'Charlie', 'David']
math_scores = [85, 60, 95, 70]
science_scores = [90, 55, 98, 75]

x_indexes = np.arange(len(students))
bar_width = 0.35

fig, ax = plt.subplots(figsize=(8, 4.5))

# Grouped Bar Chart
ax.bar(x_indexes - bar_width/2, math_scores, width=bar_width, color='royalblue', label='Math')
ax.bar(x_indexes + bar_width/2, science_scores, width=bar_width, color='coral', label='Science')

ax.set_title("Student Subject Performance Comparison", fontsize=13, fontweight='bold', pad=10)
ax.set_xlabel("Student Name", fontweight='bold')
ax.set_ylabel("Score (%)", fontweight='bold')
ax.set_xticks(x_indexes)
ax.set_xticklabels(students)
ax.legend(loc='upper right')
ax.grid(True, linestyle=':', alpha=0.5)

plt.tight_layout()
plt.savefig("project1_student_performance.png", bbox_inches='tight')
plt.close()

print("Project 1 saved as 'project1_student_performance.png'!")


print("\n=================================================================")
print("  PROJECT 2: STOCK PRICE & MOVING AVERAGE TRACKER")
print("=================================================================")

# Synthetic Stock Data across 10 Days
days = np.arange(1, 11)
stock_price = np.array([100, 102, 101, 105, 108, 107, 112, 115, 114, 120])
moving_avg = np.convolve(stock_price, np.ones(3)/3, mode='valid')

plt.figure(figsize=(8, 4.5))
plt.plot(days, stock_price, color='navy', marker='o', linewidth=2, label='Daily Stock Price')
plt.plot(days[2:], moving_avg, color='crimson', linestyle='--', linewidth=2, label='3-Day Moving Average')

plt.title("TechCorp Stock Price Trend & Moving Average", fontsize=13, fontweight='bold', pad=10)
plt.xlabel("Trading Day", fontweight='bold')
plt.ylabel("Stock Price ($)", fontweight='bold')
plt.legend(loc='upper left')
plt.grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()
plt.savefig("project2_stock_tracker.png", bbox_inches='tight')
plt.close()

print("Project 2 saved as 'project2_stock_tracker.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `x_indexes - bar_width/2` & `x_indexes + bar_width/2`: Positions Math and Science bars side-by-side without overlapping.
   - `ax.set_xticks(x_indexes)` & `ax.set_xticklabels(students)`: Maps numerical index positions to student names.
   - `np.convolve(stock_price, np.ones(3)/3, mode='valid')`: Calculates 3-day rolling moving average of stock prices.
   - `plt.savefig(...)`: Saves both high-res charts to PNG files.

8. SHOW THE OUTPUT:
   =================================================================
     PROJECT 1: ACADEMIC STUDENT PERFORMANCE DASHBOARD
   =================================================================
   Project 1 saved as 'project1_student_performance.png'!

   =================================================================
     PROJECT 2: STOCK PRICE & MOVING AVERAGE TRACKER
   =================================================================
   Project 2 saved as 'project2_stock_tracker.png'!

9. EXPLAIN THE OUTPUT:
   Project 1 generated a grouped bar chart comparing Math vs Science scores per student. 
   Project 2 generated a stock trend line chart with a smooth 3-day moving average overlay.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Add horizontal threshold line at Y=100 in Project 2.
    plt.axhline(y=100, color='gray', linestyle=':')

11. ONE SMALL CHALLENGE:
    Export Project 2 as a vector PDF document using `plt.savefig("stock_tracker.pdf")`.

12. COMMON MISTAKE:
    Not offsetting bar positions (`x - width/2`, `x + width/2`) in grouped bar charts, causing bars to draw on top of each other.

13. ONE INTERVIEW QUESTION:
    Question: How do you create grouped side-by-side bar charts in Matplotlib?
    Answer: By shifting the X-coordinates of each category bar series by half the bar width (`x - width/2` and `x + width/2`).

14. SUMMARY:
   Matplotlib enables creating publication-quality grouped bar charts, stock moving average overlays, and analytical dashboards.
"""
