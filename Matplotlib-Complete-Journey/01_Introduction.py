r"""
===============================================================================
MATPLOTLIB COMPLETE JOURNEY: 01_Introduction.py
===============================================================================
Lesson 1: Introduction to Matplotlib & Pyplot
===============================================================================

1. TOPIC NAME:
   Introduction to Matplotlib & `pyplot`

2. SIMPLE EXPLANATION:
   Matplotlib is the foundational 2D data visualization library in Python. 
   It provides the `pyplot` module (aliased as `plt`), which acts like a digital 
   artist's canvas, allowing us to create line graphs, bar charts, scatter plots, 
   and histograms easily.

3. WHY DO WE USE IT?
   Numbers alone in tables are hard to interpret. Visual charts make trends, 
   patterns, outliers, and relationships immediately clear to human eyes.

4. REAL-LIFE EXAMPLE:
   Imagine a blank drawing canvas where `plt.plot()` draws lines, `plt.title()` writes 
   the heading at the top, and `plt.savefig()` frames the picture onto disk.

5. SYNTAX:
   import matplotlib
   matplotlib.use('Agg')
   import matplotlib.pyplot as plt

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')  # Headless backend to render images cleanly without GUI popups
import matplotlib.pyplot as plt

# Checking Matplotlib version
print("Matplotlib Version:", matplotlib.__version__)

# Simple X and Y points
x = [1, 2, 3, 4]
y = [10, 20, 15, 25]

# Create a basic plot figure
plt.figure()
plt.plot(x, y)
plt.title("My First Matplotlib Canvas")

# Save canvas to image file
plt.savefig("01_intro_canvas.png")
plt.close()

print("Canvas successfully plotted and saved as '01_intro_canvas.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `matplotlib.use('Agg')`: Configures non-interactive rendering backend to save images directly without popping up GUI windows.
   - `import matplotlib.pyplot as plt`: Imports the `pyplot` module and aliases it as `plt`.
   - `x = [1, 2, 3, 4]` & `y = [10, 20, 15, 25]`: Defines X-axis coordinates and corresponding Y-axis values.
   - `plt.plot(x, y)`: Draws a line connecting the points `(1,10)`, `(2,20)`, `(3,15)`, `(4,25)`.
   - `plt.savefig("01_intro_canvas.png")`: Exports plot image to disk.
   - `plt.close()`: Clears memory buffer.

8. SHOW THE OUTPUT:
   Matplotlib Version: 3.10.0
   Canvas successfully plotted and saved as '01_intro_canvas.png'!

9. EXPLAIN THE OUTPUT:
   Matplotlib initialized the Pyplot canvas, drew a 4-point line graph, and saved it to an image file.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Plot points x=[0, 5], y=[0, 100] and save figure.
    plt.figure()
    plt.plot([0, 5], [0, 100])
    plt.savefig("practice_line.png")
    plt.close()
    print("Practice figure saved!")

11. ONE SMALL CHALLENGE:
    Create a plot with 3 data points `(1,2), (2,4), (3,6)` and save it.

12. COMMON MISTAKE:
    Forgetting `plt.close()` after `plt.savefig()`, causing old data lines to bleed into subsequent plots in the same script.

13. ONE INTERVIEW QUESTION:
    Question: What is `pyplot` in Matplotlib?
    Answer: `pyplot` is a state-based interface module in Matplotlib (imported as `plt`) that provides functions for creating figures, drawing plots, decorating axes, and saving images.

14. SUMMARY:
   Matplotlib `pyplot` (`plt`) provides the drawing engine for plotting 2D charts in Python.
"""
