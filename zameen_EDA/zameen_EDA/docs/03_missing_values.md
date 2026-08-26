# 3. Missing Values Treatment

In this section we:
- Identify missing values overall and per column.
- Decide appropriate strategies for each column type (numeric vs categorical).
- Impute missing numeric values with medians and low-missing categorical values with their mode.
- Briefly justify the chosen treatment.

## Strategy

| Column Type  | Strategy                                      |
|--------------|-----------------------------------------------|
| Numeric      | Median imputation (robust to outliers)        |
| Categorical  | Mode imputation (if < 50% missing)            |
| Description  | Leave unchanged; derive length with missing text treated as empty |

> **Note**: Columns with more than 50% missing values are left as-is or dropped depending on relevance.
