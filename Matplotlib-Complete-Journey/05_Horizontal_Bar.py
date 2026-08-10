r"""
===============================================================================
MATPLOTLIB COMPLETE JOURNEY: 05_Horizontal_Bar.py
===============================================================================
Lesson 5: Creating Horizontal Bar Charts (plt.barh)
===============================================================================

1. TOPIC NAME:
   Horizontal Bar Charts (`plt.barh()`, `color`, `height`)

2. SIMPLE EXPLANATION:
   Horizontal bar charts display bars lying horizontally (left to right). 
   Categories are placed on the vertical Y-axis and numerical values on the X-axis. 
   We use `plt.barh(categories, values)`.

3. WHY DO WE USE IT?
   Horizontal bar charts are ideal when category names are long (like full country names 
   or department names) so text does not overlap or require tilting.

4. REAL-LIFE EXAMPLE:
   Displaying top 10 movies by box office revenue where movie titles are long text strings.

5. SYNTAX:
   plt.barh(categories, values, color='teal', height=0.5)

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Dataset: City Population (Millions)
cities = ['New York City', 'Los Angeles', 'Chicago', 'Houston']
population = [8.4, 3.8, 2.7, 2.3]

plt.figure(figsize=(7, 4))
plt.barh(cities, population, color='teal', height=0.5)

plt.title("US City Population Comparison")
plt.xlabel("Population (Millions)")
plt.ylabel("City")

plt.savefig("05_horizontal_bar.png")
plt.close()

print("Horizontal bar chart saved as '05_horizontal_bar.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `plt.barh(cities, population)`: Creates horizontal bars with category names on Y-axis and lengths matching population on X-axis.
   - `height=0.5`: Controls vertical thickness of bars.
   - `plt.xlabel("Population")`: Labels the horizontal X-axis.

8. SHOW THE OUTPUT:
   Horizontal bar chart saved as '05_horizontal_bar.png'!

9. EXPLAIN THE OUTPUT:
   New York City displays the longest horizontal bar at 8.4M, followed by LA, Chicago, and Houston.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Plot horizontal bar chart for survey responses: ['Yes', 'No'], [120, 45].
    plt.figure()
    plt.barh(['Yes', 'No'], [120, 45], color=['green', 'red'])
    plt.savefig("survey_barh.png")
    plt.close()
    print("Practice horizontal bar chart saved!")

11. ONE SMALL CHALLENGE:
    Create a horizontal bar chart displaying 3 company departments and their employee counts.

12. COMMON MISTAKE:
    Confusing `plt.bar()` with `plt.barh()`. `bar()` uses parameter `width`, whereas `barh()` uses parameter `height`.

13. ONE INTERVIEW QUESTION:
    Question: When is a Horizontal Bar Chart (`plt.barh()`) better than a Vertical Bar Chart (`plt.bar()`)?
    Answer: When category labels are long text strings that would overlap or be hard to read on a horizontal X-axis.

14. SUMMARY:
   `plt.barh()` creates horizontal bar charts for clear display of long category names.
"""
