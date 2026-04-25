# 06_analysis.py — Univariate & Bivariate Analysis

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

RANDOM_STATE = 42

# --- Univariate Analysis ---

# Histograms for numeric variables
for col in ['price', 'area', 'price_per_sqft']:
    if col in df.columns:
        plt.figure(figsize=(8, 4))
        sns.histplot(df[col].dropna(), kde=True)
        plt.title(f"Distribution of {col}")
        plt.xlabel(col)
        plt.ylabel("Count")
        plt.show()

# Countplots for categorical variables
for col in ['city_clean', 'property_type_clean', 'bedrooms']:
    if col in df.columns:
        plt.figure(figsize=(10, 4))
        order = df[col].value_counts().head(15).index
        sns.countplot(data=df, x=col, order=order)
        plt.title(f"Countplot of {col}")
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.show()

# --- Bivariate Analysis ---

# Correlation heatmap
numeric_df = df.select_dtypes(include=[np.number]).copy()
plt.figure(figsize=(10, 8))
sns.heatmap(numeric_df.corr(), annot=False, cmap="viridis")
plt.title("Correlation Heatmap")
plt.show()

# Median price by city
if 'price' in df.columns and 'city_clean' in df.columns:
    city_price = df.groupby('city_clean')['price'].median().sort_values(ascending=False).head(15)
    plt.figure(figsize=(10, 4))
    sns.barplot(x=city_price.index, y=city_price.values)
    plt.title("Median Price by City (Top 15)")
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.show()

# Median price by property type
if 'price' in df.columns and 'property_type_clean' in df.columns:
    type_price = df.groupby('property_type_clean')['price'].median().sort_values(ascending=False)
    plt.figure(figsize=(10, 4))
    sns.barplot(x=type_price.index, y=type_price.values)
    plt.title("Median Price by Property Type")
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.show()

# Boxplots
if 'price' in df.columns and 'city_clean' in df.columns:
    top_cities = df['city_clean'].value_counts().head(8).index
    plt.figure(figsize=(12, 5))
    sns.boxplot(data=df[df['city_clean'].isin(top_cities)], x='city_clean', y='price')
    plt.title("Price Distribution by City (Top 8)")
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.show()

if 'price' in df.columns and 'bedrooms' in df.columns:
    top_beds = df['bedrooms'].value_counts().head(8).index
    plt.figure(figsize=(8, 5))
    sns.boxplot(data=df[df['bedrooms'].isin(top_beds)], x='bedrooms', y='price')
    plt.title("Price Distribution by Number of Bedrooms")
    plt.tight_layout()
    plt.show()

# Scatter: price vs area
if 'price' in df.columns and 'area' in df.columns:
    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=df.sample(min(5000, len(df)), random_state=RANDOM_STATE),
                    x='area', y='price', alpha=0.5)
    plt.title("Price vs Area (sampled)")
    plt.tight_layout()
    plt.show()
