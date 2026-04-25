# 4. Data Cleaning & Consistency

In this section we:
- Standardize city names using fuzzy matching (e.g., `Lahore`, `Lahor`, `lahore` → `Lahore`).
- Detect and correct inconsistent property types.
- Remove outliers in key numeric variables (e.g., price, area) using the IQR method.

## City Name Standardization
Using **FuzzyWuzzy** library with a similarity threshold of **85%** — only replaces city names if the match score is high enough.

## Outlier Removal — IQR Method

Formula:
- **Lower bound** = Q1 - 1.5 × IQR
- **Upper bound** = Q3 + 1.5 × IQR

Applied on: `price`, `area`

> **Note**: Thresholds for outlier removal are **business decisions**. In a real project, validate with domain experts.
