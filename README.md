# InsightIQ-Sales-Analytics
Business Intelligence and Sales Analytics Platform

## Data check

From the repository root, install the Python dependency and run the quality
check and cleaning script:

```powershell
python -m pip install -r requirements.txt
python notebooks/01_data_check.py
```

The script reads `data/raw/sales_raw.csv` without modifying it and writes
`data/processed/sales_clean.csv`. It parses the six timestamp columns, reports
data-quality checks, maps customer states to regions, adds `ORDER_MONTH`, fills
missing country values, and groups product categories into the ten most common
values plus `Other`.
