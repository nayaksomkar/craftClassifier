"""
Product Clustering Test - Unsupervised Segmentation
Groups similar products together using KMeans algorithm

Usage:
    python segmentationTest.py
"""

# Import required libraries
from sklearn.feature_extraction.text import TfidfVectorizer  # Text to numbers
from sklearn.cluster import KMeans  # Clustering algorithm

# ===== SAMPLE PRODUCTS =====
# Example product descriptions for clustering
product_descriptions = [
    "Handwoven Cotton Saree from Bengal",
    "Brass Metal Pot traditional home decor",
    "Silk Kurta from Varanasi"
]

# ===== TEXT VECTORIZATION =====
# Convert product descriptions into numbers for clustering
# TfidfVectorizer: converts words to numbers, removes common English words
vectorizer = TfidfVectorizer(stop_words='english')
X = vectorizer.fit_transform(product_descriptions)

# ===== CLUSTERING =====
# KMeans: groups products into clusters (groups similar products)
# n_clusters=2: create 2 groups
kmeans = KMeans(n_clusters=2, random_state=42)
kmeans.fit(X)  # Find the clusters

# ===== GET CLUSTER LABELS =====
# Get which cluster each product belongs to
labels = kmeans.labels_

# ===== DISPLAY RESULTS =====
print("=== CLUSTERING RESULTS ===")
for i, label in enumerate(labels):
    # Show each product and its assigned cluster
    print(f"Product: {product_descriptions[i]}")
    print(f"  Cluster: {label}\n")
