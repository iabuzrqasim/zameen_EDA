# Pakistan Real Estate Market Analysis | Exploratory Data Analysis

An exploratory analysis pipeline for residential property listings from Zameen.com. The project prepares listing data, standardizes selected categories, engineers comparable features, and creates price and distribution visualizations.

## Objective

The analysis is designed to investigate how city, property type, area, bedrooms, baths, and listing metadata relate to listed property prices. It is descriptive analysis, not a price-prediction model.

## Dataset

The scripts expect an Excel workbook named `scraped_zameen_data.xlsx` in `data/raw/`. The expected source columns are `City`, `Location`, `Area`, `Area Unit`, `Price`, `Property Type`, `Bedrooms`, `Baths`, `Kitchens`, `Date Added`, and `Description`; missing source columns are handled by the loader.

The workbook is not currently included in this repository, so numeric findings and final insights cannot be verified from the checked-in files. Add the original dataset locally before running the pipeline. Do not add it to version control if its license or size does not permit that.

## Methods

- Parse PKR, crore, lakh, million, and common area-unit formats into numeric values.
- Report missingness and use median/mode imputation for fields suitable for analysis; descriptions are left unchanged.
- Standardize city names with a high-threshold fuzzy match and normalize property types.
- Preserve price and area outliers by default. IQR filtering remains available as an explicit option in `clean_data` when domain review justifies it.
- Create price per square foot, posting year/month, description length, and bed-bath ratio features.
- Save distributions, category counts, median-price comparisons, a correlation heatmap, and price-versus-area output to `visuals/`.

## Project Structure

```text
zameen_EDA/
├── data/raw/                  # Place the source workbook here
├── docs/                      # Analysis-stage documentation
├── src/
│   ├── 01_imports.py
│   ├── 02_data_loading.py
│   ├── 03_missing_values.py
│   ├── 04_data_cleaning.py
│   ├── 05_feature_engineering.py
│   ├── 06_analysis.py
│   └── run_analysis.py        # Reproducible entry point
├── visuals/                   # Generated PNG charts
├── .gitignore
├── README.md
└── requirements.txt
```

## How to Run

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python src/run_analysis.py
```

You can also provide another workbook path:

```bash
python src/run_analysis.py path/to/listings.xlsx
```

## Documentation

The staged notes are in `docs/`. The insights and conclusion documents intentionally remain prompts until the dataset is available and the generated results have been reviewed.

## Future Improvements

- Add data provenance, licensing, and a reproducible sample or data dictionary.
- Validate fuzzy matches against a reviewed city reference list.
- Compare results with and without reviewed outlier exclusions.
- Add neighborhood-level analysis and a time trend when date coverage supports it.
- Add focused tests for parsers and cleaning rules.

## Suggested GitHub Presentation

**Description:** Exploratory Data Analysis of Pakistan's real estate market using Python, data cleaning, fuzzy matching, and data visualization.

**Topics:** `python`, `pandas`, `numpy`, `matplotlib`, `seaborn`, `data-analysis`, `exploratory-data-analysis`, `real-estate`, `pakistan`, `fuzzy-matching`
