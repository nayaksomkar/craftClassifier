"""
Product Segmentation Engine - Main Classification Script
Classifies products into categories and assigns tags using ML

Usage:
    python segmentationEngine.py
"""

# Import required libraries
from sklearn.model_selection import train_test_split  # For splitting data
from sklearn.linear_model import LogisticRegression   # Classification model
from sklearn.feature_extraction.text import TfidfVectorizer  # Text to numbers
import json  # For JSON file handling

# ===== SAMPLE DATA =====
# Example product names and their categories
product_names = [
    "Handwoven Cotton Saree", 
    "Brass Metal Pot", 
    "Silk Kurta", 
    "Wooden Carving", 
    "Pottery Vase"
]

# Corresponding categories for each product
categories = [
    "Clothes", 
    "Handicrafts", 
    "Clothes", 
    "Handicrafts", 
    "Handicrafts"
]

# ===== TEXT VECTORIZATION =====
# Convert text descriptions into numbers for ML model
# TfidfVectorizer: converts words to numbers, removes common English words
vectorizer = TfidfVectorizer(stop_words='english')

# ===== DATA SPLITTING =====
# Split data: 80% training, 20% testing
X_train, X_test, y_train, y_test = train_test_split(
    product_names, 
    categories, 
    test_size=0.2,
    random_state=42
)

# ===== VECTORIZATION =====
# Convert training data to numbers
X_train_vect = vectorizer.fit_transform(X_train)
# Convert test data to numbers (using same vectorizer)
X_test_vect = vectorizer.transform(X_test)

# ===== MODEL TRAINING =====
# Create and train the classifier
model = LogisticRegression(max_iter=100)  # ML model that learns patterns
model.fit(X_train_vect, y_train)  # Train with our data

# ===== PREDICTIONS =====
# Use trained model to predict categories for test data
predictions = model.predict(X_test_vect)

# Print predicted categories for each test product
print("=== PREDICTIONS ===")
for product, predicted_category in zip(X_test, predictions):
    print(f"Product: {product} | Category: {predicted_category}")

# ===== CREATE OUTPUT =====
# Create final output with products and their tags
segmented_products = [
    {
        "product_id": 1,
        "name": "Handwoven Cotton Saree",
        "tags": ["Clothes", "Cotton", "Handloom"]
    },
    {
        "product_id": 2,
        "name": "Brass Metal Pot",
        "tags": ["Handicrafts", "Metal Crafts", "Home Decor"]
    }
]

# ===== SAVE RESULTS =====
# Save the tagged products to JSON file
with open('segmented_products.json', 'w', encoding='utf-8') as f:
    json.dump(segmented_products, f, indent=2)
    print("\n✓ Results saved to segmented_products.json")

