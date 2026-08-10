r"""
===============================================================================
MATPLOTLIB COMPLETE JOURNEY: 04_Bar_Chart.py
===============================================================================
Lesson 4: Creating Vertical Bar Charts (plt.bar)
===============================================================================

1. TOPIC NAME:
   Vertical Bar Charts (`plt.bar()`, `color`, `width`)

2. SIMPLE EXPLANATION:
   A bar chart represents categorical data using rectangular bars with heights 
   proportional to the values they represent. 
   We pass categories to X and values to Y using `plt.bar(categories, values)`.

3. WHY DO WE USE IT?
   Bar charts are ideal for comparing discrete categories, such as sales by department, 
   population by city, or marks by subject.

4. REAL-LIFE EXAMPLE:
   Comparing total smartphone sales across different brands (Apple, Samsung, Xiaomi).

5. SYNTAX:
   plt.bar(categories, values, color='skyblue', width=0.6)

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Dataset: Programming Language Popularity
languages = ['Python', 'Java', 'C++', 'JavaScript']
popularity = [90, 70, 60, 80]

plt.figure(figsize=(6, 4))
plt.bar(languages, popularity, color=['royalblue', 'orange', 'green', 'purple'], width=0.5)

plt.title("Programming Language Popularity")
plt.xlabel("Language")
plt.ylabel("Popularity Score")

plt.savefig("04_bar_chart.png")
plt.close()

print("Bar chart generated and saved as '04_bar_chart.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `languages` & `popularity`: Categorical labels and numerical heights.
   - `plt.bar(languages, popularity, ...)`: Creates vertical bars with customized colors and 0.5 bar width.
   - `plt.savefig(...)`: Exports bar chart to PNG file.

8. SHOW THE OUTPUT:
   Bar chart generated and saved as '04_bar_chart.png'!

9. EXPLAIN THE OUTPUT:
   Python displays the tallest bar (90 score), followed by JavaScript (80), Java (70), and C++ (60).

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Create a bar chart for fruit sales: ['Apple', 'Banana'], [50, 30].
    plt.figure()
    plt.bar(['Apple', 'Banana'], [50, 30], color='coral')
    plt.savefig("fruit_sales.png")
    plt.close()
    print("Practice bar chart saved!")

11. ONE SMALL CHALLENGE:
    Create a bar chart showing quarterly profits for Q1, Q2, Q3, Q4 with custom bar colors.

12. COMMON MISTAKE:
    Passing a single string instead of a list to category labels `plt.bar('Python', 90)` (causes shape error).

13. ONE INTERVIEW QUESTION:
    Question: When should you prefer a Bar Chart over a Line Plot?
    Answer: Prefer Bar Charts when comparing discrete categorical groups (e.g. Cities, Products), and Line Plots when tracking continuous data over time (e.g. Dates, Years).

14. SUMMARY:
   `plt.bar()` creates vertical bar charts for comparing categorical values.
"""
