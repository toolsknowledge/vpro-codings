
# K-Means Clustering using Machine Learning

# Step 1: Import Libraries
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans

# Step 2: Prepare Dataset
data = np.array([2, 4, 10, 12, 3, 20, 30, 11, 25])

# Step 3: Convert data into 2D format
X = data.reshape(-1, 1)

# Step 4: Create K-Means Model
model = KMeans(
    n_clusters=2,
    init=np.array([[7], [25]]),
    n_init=1,
    random_state=42
)

# Step 5: Train the Model
model.fit(X)

# Step 6: Predict Clusters
labels = model.predict(X)

# Step 7: Display Results
for point, label in zip(data, labels):

    if label == 0:
        cluster = "C1"
    else:
        cluster = "C2"

    print(point, "->", cluster)

# Step 8: Display Final Centroids
print("\nFinal Centroids:")
print(model.cluster_centers_)

# Step 9: Display Cluster Groups
print("\nCluster 1:", data[labels == 0])
print("Cluster 2:", data[labels == 1])
