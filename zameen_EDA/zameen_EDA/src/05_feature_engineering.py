# 05_feature_engineering.py — Feature Engineering

import numpy as np

# Price per square foot
if 'price' in df.columns and 'area' in df.columns:
    df['price_per_sqft'] = df['price'] / df['area']

# Posting year and month
if 'date_posted' in df.columns:
    df['posting_year'] = df['date_posted'].dt.year
    df['posting_month'] = df['date_posted'].dt.month

# Description length (listing quality proxy)
if 'description' in df.columns:
    df['description_length'] = df['description'].astype(str).str.len()

# Bed-bath ratio
if 'bedrooms' in df.columns and 'baths' in df.columns:
    df['bed_bath_ratio'] = df['bedrooms'] / (df['baths'].replace(0, np.nan))

print("Engineered features added. Preview:")
print(df.head())
