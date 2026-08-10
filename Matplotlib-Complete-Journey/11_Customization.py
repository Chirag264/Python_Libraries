r"""
===============================================================================
MATPLOTLIB COMPLETE JOURNEY: 11_Customization.py
===============================================================================
Lesson 11: Figure Customization (figsize, dpi, facecolor, style)
===============================================================================

1. TOPIC NAME:
   Figure Customization (`figsize`, `dpi`, `facecolor`, `plt.style.use()`)

2. SIMPLE EXPLANATION:
   We can control the overall appearance of our chart window frame. 
   - `figsize=(width, height)`: Sets chart dimensions in inches.
   - `dpi=100`: Sets resolution dots per inch.
   - `facecolor`: Sets background color of figure canvas.
   - `plt.style.use('ggplot')`: Applies built-in theme styles (like ggplot, seaborn-v0_8, dark_background).

3. WHY DO WE USE IT?
   Default Matplotlib styles can look plain. Applying themes and sizing makes charts publication-ready.

4. REAL-LIFE EXAMPLE:
   Applying a sleek dark mode theme (`dark_background`) to a cryptocurrency trading dashboard.

5. SYNTAX:
   plt.style.use('ggplot')
   plt.figure(figsize=(8, 4), dpi=100, facecolor='lightgray')

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Apply built-in 'ggplot' style theme
plt.style.use('ggplot')

x = [1, 2, 3, 4, 5]
y = [10, 25, 20, 35, 30]

# Custom figure size and background facecolor
plt.figure(figsize=(8, 4), dpi=100, facecolor='lightyellow')
plt.plot(x, y, marker='o', linewidth=2)

plt.title("Customized ggplot Themed Figure")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")

plt.savefig("11_customization.png")
plt.close()

# Reset style back to default
plt.style.use('default')

print("Customized themed chart saved as '11_customization.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `plt.style.use('ggplot')`: Activates built-in R ggplot visual theme styling.
   - `figsize=(8, 4)`: Creates figure 8 inches wide and 4 inches high.
   - `dpi=100`: Sets render resolution (800x400 pixels total).
   - `facecolor='lightyellow'`: Colors background canvas light yellow.

8. SHOW THE OUTPUT:
   Customized themed chart saved as '11_customization.png'!

9. EXPLAIN THE OUTPUT:
   The plot displays styled ggplot gridlines, custom fonts, 8x4 size, and light yellow background.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Print list of available built-in style themes.
    print("Available Styles Sample:", plt.style.available[:5])

11. ONE SMALL CHALLENGE:
    Create a chart using `plt.style.use('dark_background')` and save it.

12. COMMON MISTAKE:
    Forgetting to reset style back to `plt.style.use('default')` after using a theme, affecting all subsequent plots in the script.

13. ONE INTERVIEW QUESTION:
    Question: What does `DPI` stand for in Matplotlib figure configuration?
    Answer: Dots Per Inch, which controls pixel resolution density of exported figures.

14. SUMMARY:
   `figsize`, `dpi`, `facecolor`, and `plt.style.use()` customize chart frame size, resolution, and theme aesthetics.
"""
