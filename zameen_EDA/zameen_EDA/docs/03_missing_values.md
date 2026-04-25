# 3. Missing Values Treatment

In this section we:
- Identify missing values overall and per column.
- Decide appropriate strategies for each column type (numeric vs categorical).
- Impute missing values using mean/median (numeric) or mode/forward-fill (categorical).
- Briefly justify the chosen treatment.

## Strategy

| Column Type  | Strategy                                      |
|--------------|-----------------------------------------------|
| Numeric      | Median imputation (robust to outliers)        |
| Categorical  | Mode imputation (if < 50% missing)            |
| Description  | Forward-fill (sparse text column)             |

> **Note**: Columns with more than 50% missing values are left as-is or dropped depending on relevance.
