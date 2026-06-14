# Craft Classifier

A simple ML tool that automatically categorizes and tags Indian handcrafted products. Built to explore machine learning and NLP without overthinking it.

## What It Does

Takes product descriptions and automatically:
- Classifies products into categories (Clothes, Handicrafts, etc.)
- Assigns relevant tags to each product
- Groups similar products together using clustering
- Outputs everything as JSON

## Why This Exists

This was a SIH (Smart India Hackathon) project for Indian Post to help organize their handcrafted product catalog. Works with things like:
- Sarees, Kurtas, traditional textiles
- Wooden carvings, metal work, pottery
- Other artisanal Indian products

---

## Setup

### 1. Create Virtual Environment

```bash
# Create venv folder (ignored by git, stays local only)
python -m venv venv

# Activate it
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

### 2. Install Requirements

```bash
# Install all dependencies
pip install -r requirements.txt
```

### 3. Run It

```bash
# Main script - tags products
python segmentationEngine.py

# Or test clustering
python segmentationTest.py
```

Check `segmented_products.json` for results

---

## Files

| File | What It Does |
|------|-------------|
| `segmentationEngine.py` | Main classifier - tags products |
| `segmentationTest.py` | Clustering - groups similar products |
| `products.csv` | Your product data (input) |
| `*.json` | Category and tag reference data |
| `segmented_products.json` | Tagged products (output) |
| `requirements.txt` | Packages to install |

---

## How It Works

1. Read product descriptions
2. Convert text to numbers (TF-IDF)
3. Train ML model to predict categories
4. Run clustering to find similar products
5. Assign tags
6. Save as JSON

---

## Dependencies

All in `requirements.txt`:
- scikit-learn (ML)
- numpy (math)
- scipy (more math)
- pandas (data)

---

**Created**: 2026  
**License**: MIT