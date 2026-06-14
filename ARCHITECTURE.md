# How It Works (Simple Version)

## Basic Flow

```
Raw Text Data
    ↓
TF-IDF Vectorizer (convert to numbers)
    ↓
Train Model (Logistic Regression)
    ↓
Predict Categories
    ↓
Cluster Products (KMeans)
    ↓
Assign Tags
    ↓
Save as JSON
```

## Key Components

### 1. TF-IDF (Text to Numbers)
- Converts product descriptions into numbers
- Removes common words (like "the", "and")
- Emphasizes important words

### 2. Logistic Regression (Classification)
- Learns patterns from training data
- Predicts which category each product belongs to
- Fast and simple

### 3. KMeans (Clustering)
- Groups similar products together
- Doesn't need labels (unsupervised)
- Helps discover patterns

## Data Flow

```
Input: products.csv
  |
  v
Load & Parse
  |
  v
Vectorize (TF-IDF)
  |
  v
Train Models
  |
  +-> Classification Model
  |
  +-> Clustering Model
  |
  v
Predict & Assign Tags
  |
  v
Output: segmented_products.json
```

## Input/Output Format

### Input: products.csv
```
name,description,category
Handwoven Cotton Saree,A traditional saree,Clothes > Cotton
Brass Metal Pot,Metal pot for home,Handicrafts > Metal Crafts
```

### Output: segmented_products.json
```json
[
  {
    "product_id": 1,
    "name": "Handwoven Cotton Saree",
    "tags": ["Clothes", "Cotton", "Handloom"]
  }
]
```

## Tech Stack

- **scikit-learn**: ML algorithms
- **Python**: Main language
- **JSON/CSV**: Data formats

That's the basic idea!
