# Development Setup

## Quick Start

```bash
# Clone repo
git clone <repo>
cd "Product segmentation"

# Virtual env
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install deps
pip install -r requirements.txt
```

## Run Code

```bash
# Main classification script
python segmentationEngine.py

# Clustering tests
python segmentationTest.py
```

## File Overview

- `segmentationEngine.py` - Main ML classification code (has comments)
- `segmentationTest.py` - Clustering experiments (has comments)  
- `products.csv` - Sample product data
- `*.json` - Category and tag data
- `requirements.txt` - Dependencies to install

## If Something Breaks

- Check if all packages installed: `pip install -r requirements.txt`
- Make sure venv is activated
- Read the error message - it usually tells you what's wrong

## Adding Code

- Add comments explaining what it does
- Keep functions small
- Test it before pushing

That's it!
