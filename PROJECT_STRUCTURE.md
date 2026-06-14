# Project Files Explained

## What's In The Folder

```
Product segmentation/
├── segmentationEngine.py        # Main script (MOST IMPORTANT)
├── segmentationTest.py          # Clustering script
├── products.csv                 # Sample product data
├── productCategory.json         # Categories reference
├── productTags.json             # Tags reference
├── categoryDetailed.json        # More category info
├── segmented_products.json      # Output (created by running script)
├── README.md                    # Start here
├── requirements.txt             # Packages to install
├── setup.py                     # Package setup (optional)
├── .gitignore                   # Ignore patterns for git
├── LICENSE                      # MIT License (optional)
└── ARCHITECTURE.md              # How it works
```

## Key Files

| File | Purpose |
|------|---------|
| `segmentationEngine.py` | **Run this** - main classification |
| `segmentationTest.py` | **Run this too** - clustering experiments |
| `products.csv` | Input: your product data |
| `segmented_products.json` | Output: tagged products |
| `requirements.txt` | What to install: `pip install -r requirements.txt` |
| `README.md` | Start here for overview |

## How It Works

```
1. You run: python segmentationEngine.py
2. Script reads: products.csv
3. Script creates: segmented_products.json
4. Done!
```

## Git Stuff

`.gitignore` tells git what NOT to upload:
- `venv/` folder (your virtual environment)
- `__pycache__/` (Python cache)
- IDE files

So when you upload to GitHub, these local folders stay local.

---

That's pretty much it!
