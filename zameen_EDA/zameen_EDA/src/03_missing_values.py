import pandas as pd
import numpy as np

def missing_value_report(dataframe):
    """Return missing counts and percentages without changing the data."""
    return pd.DataFrame({
        'missing_count': dataframe.isna().sum(),
        'missing_percent': (dataframe.isna().mean() * 100).round(2)
    }).sort_values('missing_count', ascending=False)


def treat_missing_values(dataframe):
    """Apply conservative imputations to analysis fields."""
    cleaned = dataframe.copy()
    for column in cleaned.select_dtypes(include=[np.number]):
        median = cleaned[column].median()
        if pd.notna(median):
            cleaned[column] = cleaned[column].fillna(median)
    for column in cleaned.select_dtypes(include=['object']):
        if cleaned[column].isna().mean() < 0.5:
            mode = cleaned[column].mode(dropna=True)
            if not mode.empty:
                cleaned[column] = cleaned[column].fillna(mode.iloc[0])
    return cleaned
