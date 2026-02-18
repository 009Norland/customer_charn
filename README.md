# Customer Churn Prediction ETL + ML Project

## Overview
This project performs a full ETL pipeline on telecom customer data, applies feature engineering, trains a machine learning model to predict churn, and visualizes key insights.

## Structure
- `data/` - Input CSV files for customers, usage, billing, and churn labels
- `etl.py` - Extract, transform, and merge CSV data
- `feature_engineering.py` - Create additional features for ML
- `train_model.py` - Train ML model and evaluate performance
- `visualize.py` - Visualize churn distribution and feature correlations
- `.env` - Database configuration
- `requirements.txt` - Python dependencies

## How to Run
1. Install dependencies:
```bash
pip install -r requirements.txt
