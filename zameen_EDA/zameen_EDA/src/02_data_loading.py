# 02_data_loading.py — Load & Preprocess Data

import pandas as pd
import numpy as np
import re

def load_raw_data(filepath):
    """Load the raw Excel file and show basic structure."""
    df_raw = pd.read_excel(filepath)
    print("Shape (rows, columns):", df_raw.shape)
    print("\nColumn names:\n", list(df_raw.columns))
    print("\nSample rows:")
    print(df_raw.head())
    return df_raw

def parse_price_value(x):
    """Convert price formats like 'PKR 2,500,000', '4.75 Crore', '80 Lakh' to numeric PKR."""
    if pd.isna(x):
        return np.nan
    text = str(x).lower()
    for token in ['pkr', 'rs.', 'rs', '₨']:
        text = text.replace(token, '')
    text = text.replace(',', '').strip()
    if text == '':
        return np.nan
    multiplier = 1.0
    if 'crore' in text:
        multiplier = 1e7
        text = text.replace('crore', '')
    elif 'lakh' in text or 'lac' in text:
        multiplier = 1e5
        text = text.replace('lakh', '').replace('lac', '')
    elif 'million' in text:
        multiplier = 1e6
        text = text.replace('million', '')
    text = text.strip()
    match = re.search(r"[-+]?[0-9]*\.?[0-9]+", text)
    if not match:
        return np.nan
    try:
        return float(match.group(0)) * multiplier
    except ValueError:
        return np.nan

def parse_area_value(x):
    """Convert area strings to numeric square feet."""
    if pd.isna(x):
        return np.nan
    text = str(x).lower().strip()
    multiplier = 1.0
    if 'marla' in text:
        multiplier = 272.25
    elif 'kanal' in text:
        multiplier = 5445.0
    elif 'sq. yd' in text or 'sq yd' in text or 'square yard' in text:
        multiplier = 9.0
    for token in ['marla', 'kanal', 'sq. yd.', 'sq. yd', 'sq yd', 'square yard',
                  'sq yard', 'sq. ft.', 'sq. ft', 'sq ft', 'sqft', 'square feet']:
        text = text.replace(token, '')
    text = text.replace(',', '').strip()
    match = re.search(r"[-+]?[0-9]*\.?[0-9]+", text)
    if not match:
        return np.nan
    try:
        return float(match.group(0)) * multiplier
    except ValueError:
        return np.nan

# --- Run ---
excel_path = "Copy of scraped_zameen_data.xlsx"
raw_df = load_raw_data(excel_path)

column_mapping = {
    'City': 'city', 'Location': 'location', 'Area': 'area',
    'Area Unit': 'area_unit', 'Price': 'price', 'Property Type': 'property_type',
    'Bedrooms': 'bedrooms', 'Baths': 'baths', 'Kitchens': 'kitchens',
    'Date Added': 'date_posted', 'Description': 'description'
}

available_mapping = {k: v for k, v in column_mapping.items() if k in raw_df.columns}
df = raw_df[list(available_mapping.keys())].rename(columns=available_mapping).copy()

if 'price' in df.columns:
    df['price'] = df['price'].apply(parse_price_value)
if 'area' in df.columns:
    df['area'] = df['area'].apply(parse_area_value)
if 'date_posted' in df.columns:
    df['date_posted'] = pd.to_datetime(df['date_posted'], errors='coerce')

print("\nData loaded and cleaned. Shape:", df.shape)
print(df.dtypes)
