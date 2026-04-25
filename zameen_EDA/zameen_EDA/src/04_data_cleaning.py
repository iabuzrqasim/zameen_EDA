# 04_data_cleaning.py — Data Cleaning & Consistency

import pandas as pd
from fuzzywuzzy import process

# City name standardization using fuzzy matching
if 'city' in df.columns:
    reference_cities = list(df['city'].value_counts().head(20).index)

    def standardize_city(name, choices):
        if pd.isna(name):
            return name
        name_str = str(name).strip()
        best_match, score = process.extractOne(name_str, choices)
        return best_match if score >= 85 else name_str

    df['city_clean'] = df['city'].apply(lambda x: standardize_city(x, reference_cities))

# Property type standardization
if 'property_type' in df.columns:
    df['property_type_clean'] = df['property_type'].astype(str).str.strip().str.lower()

# Outlier removal using IQR method
def remove_iqr_outliers(dataframe, column, k=1.5):
    """Remove rows outside [Q1 - k*IQR, Q3 + k*IQR]."""
    q1 = dataframe[column].quantile(0.25)
    q3 = dataframe[column].quantile(0.75)
    iqr = q3 - q1
    lower = q1 - k * iqr
    upper = q3 + k * iqr
    return dataframe[(dataframe[column] >= lower) & (dataframe[column] <= upper)]

for col in ['price', 'area']:
    if col in df.columns:
        before = len(df)
        df = remove_iqr_outliers(df, col)
        print(f"Outliers removed from '{col}': {before - len(df)} rows (remaining {len(df)})")
