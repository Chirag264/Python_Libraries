r"""
===============================================================================
MATPLOTLIB COMPLETE JOURNEY: 08_Scatter_Plot.py
===============================================================================
Lesson 8: Visualizing Relationships with Scatter Plots (plt.scatter)
===============================================================================

1. TOPIC NAME:
   Scatter Plots (`plt.scatter()`, `c`, `s`, `alpha`)

2. SIMPLE EXPLANATION:
   A Scatter Plot displays individual data points on a 2D coordinate grid to show 
   the relationship or correlation between two numerical variables. 
   Points are drawn as dots using `plt.scatter(x, y)`.

3. WHY DO WE USE IT?
   Scatter plots help us instantly see if two variables have a positive correlation 
   (both go up together), negative correlation (one goes up, other goes down), or no relationship.

4. REAL-LIFE EXAMPLE:
   Plotting House Size in square feet (X-axis) against House Price in dollars (Y-axis).

5. SYNTAX:
   plt.scatter(x, y, color='red', s=50, alpha=0.7)

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Dataset: House Size (sq ft) vs Price ($1000s)
house_size = [1000, 1200, 1500, 1800, 2200, 2500, 3000]
house_price = [200, 230, 280, 320, 400, 450, 550]

plt.figure(figsize=(7, 4))
plt.scatter(house_size, house_price, color='crimson', s=80, alpha=0.8)

plt.title("House Size vs Price Relationship")
plt.xlabel("House Size (Square Feet)")
plt.ylabel("Price ($1000s)")

plt.savefig("08_scatter_plot.png")
plt.close()

print("Scatter plot saved as '08_scatter_plot.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `house_size` & `house_price`: X and Y numerical feature coordinates.
   - `plt.scatter(x, y, color='crimson', s=80, alpha=0.8)`: Draws dot markers with size `s=80` and 80% opacity (`alpha=0.8`).

8. SHOW THE OUTPUT:
   Scatter plot saved as '08_scatter_plot.png'!

9. EXPLAIN THE OUTPUT:
   The scatter plot reveals a strong positive linear correlation: as house size increases, price increases consistently.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Scatter plot for Height vs Weight.
    height = [150, 160, 170, 180]
    weight = [50, 60, 70, 85]
    plt.figure()
    plt.scatter(height, weight, color='navy', s=50)
    plt.savefig("height_weight_scatter.png")
    plt.close()
    print("Practice scatter plot saved!")

11. ONE SMALL CHALLENGE:
    Create a scatter plot of 50 random points using `c` color array mapping to represent a 3rd feature variable.

12. COMMON MISTAKE:
    Using `plt.plot(x, y)` instead of `plt.scatter(x, y)` when plotting discrete observations, which draws connecting lines between unordered points.

13. ONE INTERVIEW QUESTION:
    Question: What does the `alpha` parameter do in `plt.scatter()`?
    Answer: `alpha` sets marker opacity/transparency between 0.0 (completely transparent) and 1.0 (opaque), making dense overlapping clusters visible.

14. SUMMARY:
   `plt.scatter()` plots individual data points to reveal correlations and patterns between numerical features.
"""
