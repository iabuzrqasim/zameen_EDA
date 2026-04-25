# 5. Feature Engineering

New features created to support deeper analysis:

| Feature             | Formula / Source                        | Purpose                              |
|---------------------|-----------------------------------------|--------------------------------------|
| `price_per_sqft`    | price / area                            | Comparable pricing across listings   |
| `posting_year`      | date_posted.year                        | Trend analysis over time             |
| `posting_month`     | date_posted.month                       | Seasonal patterns                    |
| `description_length`| len(description)                        | Proxy for listing quality/detail     |
| `bed_bath_ratio`    | bedrooms / baths                        | Property configuration insight       |
