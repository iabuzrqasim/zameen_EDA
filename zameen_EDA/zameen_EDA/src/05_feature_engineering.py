import numpy as np

def engineer_features(dataframe):
    engineered = dataframe.copy()
    if 'price' in engineered and 'area' in engineered:
        engineered['price_per_sqft'] = engineered['price'].div(
            engineered['area'].replace(0, np.nan)
        )
    if 'date_posted' in engineered:
        engineered['posting_year'] = engineered['date_posted'].dt.year
        engineered['posting_month'] = engineered['date_posted'].dt.month
    if 'description' in engineered:
        engineered['description_length'] = engineered['description'].fillna('').astype(str).str.len()
    if 'bedrooms' in engineered and 'baths' in engineered:
        engineered['bed_bath_ratio'] = engineered['bedrooms'].div(
            engineered['baths'].replace(0, np.nan)
        )
    return engineered
