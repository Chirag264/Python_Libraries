r"""
===============================================================================
SCIKIT-LEARN COMPLETE JOURNEY: 14_KMeans.py
===============================================================================
Lesson 14: Unsupervised Clustering with K-Means
===============================================================================

1. TOPIC NAME:
   K-Means Clustering (`KMeans()`, `n_clusters`, `cluster_centers_`, `inertia_`)

2. SIMPLE EXPLANATION:
   K-Means is an unsupervised clustering algorithm. 
   Unlike supervised models, K-Means does not use target labels (`y`). 
   It groups unlabeled data points into $K$ distinct clusters by placing $K$ central points 
   (centroids), calculating Euclidean distances, and adjusting centroids iteratively 
   until clusters are stable.

3. WHY DO WE USE IT?
   To discover hidden groupings inside unlabeled datasets (e.g. Customer Segmentation, 
   Anomaly Detection).

4. REAL-LIFE EXAMPLE:
   Grouping store shoppers into 3 distinct buyer categories: Budget buyers, 
   Tech enthusiasts, and Casual shoppers based on spending habits.

5. SYNTAX:
   from sklearn.cluster import KMeans
   model = KMeans(n_clusters=3, random_state=42)
   model.fit(X)
   labels = model.labels_

6. ONE EASY PROGRAM:
"""

import numpy as np
from sklearn.cluster import KMeans

# Customer Data: X1 (Spend Rating 1-100), X2 (Visit Frequency per month)
X = np.array([
    [10, 2],
    [12, 3],
    [80, 15],
    [85, 18],
    [15, 4],
    [90, 16]
])

# 1. Instantiate K-Means model to find K=2 clusters
model = KMeans(n_clusters=2, random_state=42, n_init='auto')

# 2. Fit model (finds optimal centroids)
model.fit(X)

# 3. Retrieve cluster labels for training points
labels = model.labels_

# 4. Retrieve cluster centers (centroids)
centroids = model.cluster_centers_

print("Assigned Clusters for data points:", labels)
print("\nCentroids:\n", centroids)

# Predict cluster for a new customer: Spend=75, Visits=12
new_customer = np.array([[75, 12]])
print("\nPredicted Cluster for new customer:", model.predict(new_customer)[0])

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `KMeans(n_clusters=2)`: Configures the algorithm to find exactly 2 clusters.
   - `model.fit(X)`: Iterates placement of 2 centroids to partition the data.
   - `model.labels_`: Returns cluster category assignments (`0` or `1`) for each data row.
   - `model.cluster_centers_`: Returns the final mean coordinate positions for the 2 centroids.

8. SHOW THE OUTPUT:
   Assigned Clusters for data points: [1 1 0 0 1 0]

   Centroids:
    [[85.         16.33333333]
    [12.33333333  3.        ]]

   Predicted Cluster for new customer: 0

9. EXPLAIN THE OUTPUT:
   The model grouped points 0, 1, 4 into Cluster 1 (Low Spend/Low Visits) and points 2, 3, 5 into Cluster 0 (High Spend/High Visits). The new customer is predicted as Cluster 0.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Print model inertia (sum of squared distances to centroids).
    print("Inertia (Lower = tighter clusters):", round(model.inertia_, 2))

11. ONE SMALL CHALLENGE:
    Implement the "Elbow Method" by plotting `inertia_` scores for $K$ values from 1 to 5.

12. COMMON MISTAKE:
    Expecting K-Means to work well on features with different scales. Like KNN, scale features using `StandardScaler` first!

13. ONE INTERVIEW QUESTION:
    Question: How does the K-Means algorithm select the optimal number of clusters?
    Answer: By using the Elbow Method: plotting the within-cluster sum of squares (Inertia) against different K values, and identifying the "elbow point" where the rate of decrease drops sharply.

14. SUMMARY:
   `KMeans` clusters unlabeled datasets into $K$ groups based on proximity to iteratively updated centroids.
"""
