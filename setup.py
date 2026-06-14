"""
Simple setup for Craft Classifier
Allows installation with: pip install -e .
"""

from setuptools import setup

# Read project description from README
with open("README.md", "r", encoding="utf-8") as f:
    description = f.read()

# Basic project configuration
setup(
    name="craftClassifier",
    version="1.0.0",
    description="ML tool for product categorization and tagging",
    long_description=description,
    long_description_content_type="text/markdown",
    author="SIH Team",
    
    # Required packages
    install_requires=[
        "scikit-learn>=1.3.2",
        "numpy>=1.24.3",
        "pandas>=2.0.3",
    ],
    
    python_requires=">=3.7",
)
