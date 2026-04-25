# 03_missing_values.py — Missing Values Treatment

import pandas as pd
import numpy as np

# Missing values overview
print("Total rows:", len(df))
print("\nMissing values per column:")
missing_counts = df.isna().sum().sort_values(ascending=False)
missing_percent = (df.isna().mean() * 100).sort_values(ascending=False)

missing_df = pd.DataFrame({
    'missing_count': missing_counts,
    'missing_percent': missing_percent.round(2)
})
print(missing_df)

# Numeric columns: median imputation
numeric_cols = df.select_dtypes(include=[np.number]).columns
for col in numeric_cols:
    df[col].fillna(df[col].median(), inplace=True)

# Categorical columns: mode imputation
categorical_cols = df.select_dtypes(include=['object']).columns
for col in categorical_cols:
    if df[col].isna().mean() < 0.5:
        mode_value = df[col].mode(dropna=True)
        if len(mode_value) > 0:
            df[col].fillna(mode_value[0], inplace=True)

# Description: forward-fill
if 'description' in df.columns:
    df['description'] = df['description'].ffill()

print("\nMissing values after imputation:")
print(df.isna().sum()[df.isna().sum() > 0])
