import pandas as pd
try:
    from fuzzywuzzy import process
except ImportError:
    from difflib import get_close_matches
    from difflib import SequenceMatcher

    class _ProcessFallback:
        @staticmethod
        def extractOne(value, choices):
            matches = get_close_matches(value, choices, n=1, cutoff=0)
            if not matches:
                return None, 0
            candidate = matches[0]
            score = SequenceMatcher(None, value.lower(), candidate.lower()).ratio() * 100
            return candidate, round(score)

    process = _ProcessFallback()

# City name standardization using fuzzy matching
def standardize_city(name, choices, threshold=85):
    if pd.isna(name):
        return name
    name_str = str(name).strip()
    if not choices:
        return name_str
    best_match, score = process.extractOne(name_str, choices)
    return best_match if score >= threshold else name_str

# Outlier removal using IQR method
def remove_iqr_outliers(dataframe, column, k=1.5):
    """Remove rows outside [Q1 - k*IQR, Q3 + k*IQR]."""
    q1 = dataframe[column].quantile(0.25)
    q3 = dataframe[column].quantile(0.75)
    iqr = q3 - q1
    lower = q1 - k * iqr
    upper = q3 + k * iqr
    return dataframe[(dataframe[column] >= lower) & (dataframe[column] <= upper)]

def clean_data(dataframe, remove_outliers=False):
    """Standardize categories; retain outliers unless explicitly requested."""
    cleaned = dataframe.copy()
    if 'city' in cleaned:
        reference_cities = list(cleaned['city'].dropna().value_counts().head(20).index)
        cleaned['city_clean'] = cleaned['city'].apply(
            lambda value: standardize_city(value, reference_cities)
        )
    if 'property_type' in cleaned:
        cleaned['property_type_clean'] = (
            cleaned['property_type'].astype('string').str.strip().str.lower()
        )
    if remove_outliers:
        for column in ['price', 'area']:
            if column in cleaned:
                cleaned = remove_iqr_outliers(cleaned, column)
    return cleaned
