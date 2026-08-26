from pathlib import Path


def _save_figure(output_dir, filename):
    output_dir.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(output_dir / filename, dpi=150, bbox_inches='tight')
    plt.close()


def create_visualizations(dataframe, output_dir='visuals', random_state=42):
    """Create the existing EDA charts and save them as PNG files."""
    import matplotlib.pyplot as plt
    import numpy as np
    import seaborn as sns

    output_dir = Path(output_dir)
    saved_files = []
    for column in ['price', 'area', 'price_per_sqft']:
        if column in dataframe:
            plt.figure(figsize=(8, 4))
            sns.histplot(dataframe[column].dropna(), kde=True)
            plt.title(f'Distribution of {column}')
            plt.xlabel(column)
            plt.ylabel('Count')
            filename = f'distribution_{column}.png'
            _save_figure(output_dir, filename)
            saved_files.append(output_dir / filename)

    for column in ['city_clean', 'property_type_clean', 'bedrooms']:
        if column in dataframe:
            plt.figure(figsize=(10, 4))
            order = dataframe[column].value_counts().head(15).index
            sns.countplot(data=dataframe, x=column, order=order)
            plt.title(f'Listings by {column}')
            plt.xlabel(column)
            plt.ylabel('Listings')
            plt.xticks(rotation=45, ha='right')
            filename = f'count_{column}.png'
            _save_figure(output_dir, filename)
            saved_files.append(output_dir / filename)

    numeric_df = dataframe.select_dtypes(include=[np.number])
    if not numeric_df.empty:
        plt.figure(figsize=(10, 8))
        sns.heatmap(numeric_df.corr(), annot=False, cmap='viridis')
        plt.title('Correlation Heatmap')
        filename = 'correlation_heatmap.png'
        _save_figure(output_dir, filename)
        saved_files.append(output_dir / filename)

    if {'price', 'city_clean'}.issubset(dataframe.columns):
        city_price = dataframe.groupby('city_clean')['price'].median().sort_values(ascending=False).head(15)
        plt.figure(figsize=(10, 4))
        sns.barplot(x=city_price.index, y=city_price.values)
        plt.title('Median Price by City (Top 15)')
        plt.xlabel('City')
        plt.ylabel('Median price (PKR)')
        plt.xticks(rotation=45, ha='right')
        filename = 'median_price_by_city.png'
        _save_figure(output_dir, filename)
        saved_files.append(output_dir / filename)

    if {'price', 'property_type_clean'}.issubset(dataframe.columns):
        type_price = dataframe.groupby('property_type_clean')['price'].median().sort_values(ascending=False)
        plt.figure(figsize=(10, 4))
        sns.barplot(x=type_price.index, y=type_price.values)
        plt.title('Median Price by Property Type')
        plt.xlabel('Property type')
        plt.ylabel('Median price (PKR)')
        plt.xticks(rotation=45, ha='right')
        filename = 'median_price_by_property_type.png'
        _save_figure(output_dir, filename)
        saved_files.append(output_dir / filename)

    if {'price', 'area'}.issubset(dataframe.columns):
        sample = dataframe.sample(min(5000, len(dataframe)), random_state=random_state)
        plt.figure(figsize=(8, 5))
        sns.scatterplot(data=sample, x='area', y='price', alpha=0.5)
        plt.title('Price vs Area')
        plt.xlabel('Area (sq ft)')
        plt.ylabel('Price (PKR)')
        filename = 'price_vs_area.png'
        _save_figure(output_dir, filename)
        saved_files.append(output_dir / filename)
    return saved_files
