# 2. Data Understanding & Preprocessing

In this section we:
- Load the dataset from `Copy of scraped_zameen_data.xlsx`.
- Inspect basic information and column names.
- Select only relevant columns (city, location, price, property type, area, beds, baths, etc.).
- Clean messy columns (remove `PKR`, commas, whitespace) and convert numeric columns.
- Optionally convert different area units to a common unit (e.g., square feet).

## Columns Used

| Original Column | Renamed To    |
|-----------------|---------------|
| City            | city          |
| Location        | location      |
| Area            | area          |
| Area Unit       | area_unit     |
| Price           | price         |
| Property Type   | property_type |
| Bedrooms        | bedrooms      |
| Baths           | baths         |
| Kitchens        | kitchens      |
| Date Added      | date_posted   |
| Description     | description   |

## Price Formats Handled
- `PKR 2,500,000`
- `4.75 Crore`
- `80 Lakh`
- `1.2 Million`

## Area Units Converted to Square Feet
- **Marla** → 272.25 sq ft
- **Kanal** → 5445 sq ft
- **Sq. Yd.** → 9 sq ft
