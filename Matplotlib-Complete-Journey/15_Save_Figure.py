r"""
===============================================================================
MATPLOTLIB COMPLETE JOURNEY: 15_Save_Figure.py
===============================================================================
Lesson 15: Exporting & Saving Figures (plt.savefig, dpi, bbox_inches)
===============================================================================

1. TOPIC NAME:
   Exporting Figures (`plt.savefig()`, `dpi=300`, `bbox_inches='tight'`, `transparent=True`)

2. SIMPLE EXPLANATION:
   To use your charts in reports, websites, or research papers, you must save them 
   to disk image files (PNG, JPG, PDF, SVG). 
   We use `plt.savefig('filename.png')`. 
   `dpi=300` ensures high resolution, and `bbox_inches='tight'` prevents text labels from being cropped out.

3. WHY DO WE USE IT?
   `plt.savefig()` automates saving charts inside Python scripts, allowing batch 
   generation of hundreds of high-res report images automatically.

4. REAL-LIFE EXAMPLE:
   Exporting a high-definition 300 DPI chart image to insert into a PDF research report or slide deck.

5. SYNTAX:
   plt.savefig('chart.png', dpi=300, bbox_inches='tight', transparent=False)

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Dataset: Product Revenue
products = ['Laptops', 'Phones', 'Tablets']
revenue = [45000, 65000, 25000]

plt.figure(figsize=(6, 4))
plt.bar(products, revenue, color=['navy', 'royalblue', 'deepskyblue'])

plt.title("Product Revenue Export")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")

# Export high-resolution image (300 DPI) with tight bounding box
plt.savefig("high_res_chart.png", dpi=300, bbox_inches='tight')
plt.savefig("high_res_chart.pdf", bbox_inches='tight')  # Vector PDF export!
plt.close()

print("High-res PNG and PDF charts saved successfully!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `plt.savefig("high_res_chart.png", dpi=300, bbox_inches='tight')`: Exports 300 DPI high-resolution PNG image with auto-trimmed margins.
   - `plt.savefig("high_res_chart.pdf")`: Exports scalable vector PDF format.
   - `plt.close()`: Frees image memory buffer.

8. SHOW THE OUTPUT:
   High-res PNG and PDF charts saved successfully!

9. EXPLAIN THE OUTPUT:
   Matplotlib generated both a high-res 300 DPI raster PNG and a vector PDF document on disk.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Save plot with transparent background.
    plt.figure()
    plt.plot([1, 2], [10, 20])
    plt.savefig("transparent_chart.png", transparent=True, bbox_inches='tight')
    plt.close()
    print("Transparent PNG saved!")

11. ONE SMALL CHALLENGE:
    Export a plot as a high-quality JPEG using `format='jpg'` and `dpi=200`.

12. COMMON MISTAKE:
    Calling `plt.show()` BEFORE `plt.savefig()`. In interactive mode, `plt.show()` clears the current figure buffer, causing `plt.savefig()` to export a blank white image! Always call `plt.savefig()` before `plt.show()` or `plt.close()`.

13. ONE INTERVIEW QUESTION:
    Question: Why is `bbox_inches='tight'` important when calling `plt.savefig()`?
    Answer: `bbox_inches='tight'` automatically calculates and expands the figure bounding box to ensure long title texts, legends, and axis labels are not clipped off at the image borders.

14. SUMMARY:
   `plt.savefig()` exports charts to PNG, PDF, or SVG image files with `dpi=300` and `bbox_inches='tight'`.
"""
