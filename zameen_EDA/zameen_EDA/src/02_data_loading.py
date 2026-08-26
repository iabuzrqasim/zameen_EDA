import pandas as pd
import numpy as np
import re
from pathlib import Path

def load_raw_data(filepath):
    """Load the raw Excel file."""
    filepath = Path(filepath)
    if not filepath.exists():
        raise FileNotFoundError(
            f"Dataset not found: {filepath}. Place the Excel file in data/raw/ "
            "or pass its path explicitly."
        )
    return pd.read_excel(filepath)

def parse_price_value(value):
    """Convert price formats like 'PKR 2,500,000', '4.75 Crore', '80 Lakh' to numeric PKR."""
    if pd.isna(value):
        return np.nan
    text = str(value).lower()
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

def parse_area_value(value):
    """Convert area strings to numeric square feet."""
    if pd.isna(value):
        return np.nan
    text = str(value).lower().strip()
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

def prepare_data(raw_df):
    """Select project columns and convert price, area, and date values."""
    column_mapping = {
        'City': 'city', 'Location': 'location', 'Area': 'area',
        'Area Unit': 'area_unit', 'Price': 'price', 'Property Type': 'property_type',
        'Bedrooms': 'bedrooms', 'Baths': 'baths', 'Kitchens': 'kitchens',
        'Date Added': 'date_posted', 'Description': 'description'
    }
    available_mapping = {
        source: target for source, target in column_mapping.items()
        if source in raw_df.columns
    }
    dataframe = raw_df[list(available_mapping)].rename(columns=available_mapping).copy()
    if 'price' in dataframe:
        dataframe['price'] = dataframe['price'].apply(parse_price_value)
    if 'area' in dataframe:
        dataframe['area'] = dataframe['area'].apply(parse_area_value)
    if 'date_posted' in dataframe:
        dataframe['date_posted'] = pd.to_datetime(dataframe['date_posted'], errors='coerce')
    return dataframe


if __name__ == '__main__':
    default_path = Path(__file__).parents[1] / 'data' / 'raw' / 'scraped_zameen_data.xlsx'
    loaded_df = prepare_data(load_raw_data(default_path))
    print('Shape (rows, columns):', loaded_df.shape)
    print('\nColumn names:', list(loaded_df.columns))
    print(loaded_df.head())
