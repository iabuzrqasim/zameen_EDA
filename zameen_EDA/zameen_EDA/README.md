# 🏠 Zameen.com Real Estate EDA — Pakistan Property Market Analysis

An end-to-end Exploratory Data Analysis (EDA) of residential property listings scraped from **Zameen.com** — Pakistan's largest real estate platform.

## 🎯 Objective
Identify key factors that drive property prices in Pakistan to help **real estate investors** make data-driven decisions.

## 📁 Project Structure

```
zameen_EDA/
│
├── docs/                        # Project documentation
│   ├── 01_problem_statement.md
│   ├── 02_data_understanding.md
│   ├── 03_missing_values.md
│   ├── 04_data_cleaning.md
│   ├── 05_feature_engineering.md
│   ├── 06_analysis.md
│   ├── 07_insights.md
│   └── 08_conclusion.md
│
├── src/                         # All Python code
│   ├── 01_imports.py
│   ├── 02_data_loading.py
│   ├── 03_missing_values.py
│   ├── 04_data_cleaning.py
│   ├── 05_feature_engineering.py
│   └── 06_analysis.py
│
└── README.md
```

## 🛠️ Tech Stack
- Python, Pandas, NumPy
- Matplotlib, Seaborn
- FuzzyWuzzy (city name cleaning)

## 📦 Dataset
`scraped_zameen_data.xlsx` — property listings with city, location, price, area, bedrooms, baths, property type.
