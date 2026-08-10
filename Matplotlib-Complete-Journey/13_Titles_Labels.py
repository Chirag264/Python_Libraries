r"""
===============================================================================
MATPLOTLIB COMPLETE JOURNEY: 13_Titles_Labels.py
===============================================================================
Lesson 13: Customizing Titles & Axis Labels (fontsize, color, pad)
===============================================================================

1. TOPIC NAME:
   Titles & Axis Labels Customization (`fontsize`, `color`, `fontweight`, `pad`)

2. SIMPLE EXPLANATION:
   Titles and axis labels give context to a chart. 
   We can format title text and axis label text using styling parameters like 
   `fontsize=14`, `fontweight='bold'`, `color='navy'`, and `labelpad=10`.

3. WHY DO WE USE IT?
   Unformatted chart titles look small and easy to miss. Professional styling ensures 
   headers stand out in executive slide decks.

4. REAL-LIFE EXAMPLE:
   Writing a bold, colored headline on a billboard advert so it grabs immediate attention.

5. SYNTAX:
   plt.title("Title Text", fontsize=16, fontweight='bold', color='darkblue', pad=15)
   plt.xlabel("X Axis Label", fontsize=12, color='darkgreen')
   plt.ylabel("Y Axis Label", fontsize=12, color='darkgreen')

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

days = [1, 2, 3, 4, 5]
sales = [100, 150, 120, 200, 250]

plt.figure(figsize=(7, 4))
plt.plot(days, sales, color='teal', marker='o', linewidth=2)

# Customized Title
plt.title("Daily Store Sales Performance", fontsize=14, fontweight='bold', color='darkblue', pad=12)

# Customized Axis Labels
plt.xlabel("Days of Week", fontsize=11, fontweight='bold', color='darkgreen', labelpad=8)
plt.ylabel("Sales Volume ($)", fontsize=11, fontweight='bold', color='darkgreen', labelpad=8)

plt.savefig("13_titles_labels.png", bbox_inches='tight')
plt.close()

print("Customized titles chart saved as '13_titles_labels.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `fontsize=14` & `fontweight='bold'`: Sets font size and bold weight.
   - `color='darkblue'`: Colors title text dark blue.
   - `pad=12` & `labelpad=8`: Adds spacing padding pixels between text and chart borders.
   - `bbox_inches='tight'`: Prevents text labels from getting clipped off at image edges when saving.

8. SHOW THE OUTPUT:
   Customized titles chart saved as '13_titles_labels.png'!

9. EXPLAIN THE OUTPUT:
   The plot displays prominent bold titles and styled green axis labels with clean spacing padding.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Rotate X-axis label ticks by 45 degrees.
    plt.figure()
    plt.plot(['Jan', 'Feb'], [10, 20])
    plt.xticks(rotation=45)
    plt.savefig("rotated_ticks.png", bbox_inches='tight')
    plt.close()
    print("Practice rotated ticks saved!")

11. ONE SMALL CHALLENGE:
    Create a chart with red title text `color='red'` and font size 18.

12. COMMON MISTAKE:
    Forgetting `bbox_inches='tight'` in `plt.savefig()`, causing long axis titles to be cut off outside the image boundary.

13. ONE INTERVIEW QUESTION:
    Question: How do you rotate overlapping X-axis tick labels (e.g., long date strings) in Matplotlib?
    Answer: Using `plt.xticks(rotation=45)` or `fig.autofmt_xdate()`.

14. SUMMARY:
   `fontsize`, `fontweight`, `color`, and `pad` format titles and axis labels for professional presentation.
"""
