# InsightIQ-Sales-Analytics

Business Intelligence and Sales Analytics Platform. The Week 1 data-quality
check and Power BI prototype are complete.

## Week 1 deliverables

- `data/raw/sales_raw.csv` — source data; the check script leaves it unchanged.
- `data/processed/sales_clean.csv` — CSV with parsed timestamps and chart helper
  columns.
- `notebooks/01_data_check.py` — quality checks and cleaned CSV generation.
- `reports/insightiq_week1.pbix.pbix` — Power BI report.
- `reports/insightiq_week1.png` — report screenshot.

The report contains Revenue, Orders, and Customers KPI cards, plus Sales Trend,
Category Sales, and Region Sales charts.

## Data check

From the repository root, install the Python dependency and run the script:

```powershell
python -m pip install -r requirements.txt
python notebooks/01_data_check.py
```

The script reads `data/raw/sales_raw.csv` without modifying it, reports its
shape, types, missing values, duplicates, date range, summary statistics, ID
counts, and price-check results, then writes `data/processed/sales_clean.csv`.
It parses six timestamp columns, maps customer states to regions, adds
`ORDER_MONTH`, fills missing country values with `Unknown`, and groups product
categories into the ten most frequent values plus `Other`.

## Week 1 data notes

- The source has 1,000 rows, 1,000 unique order IDs, 1,000 unique customer IDs,
  and no exact duplicate rows.
- Revenue is approximately $500,572.71. Every row differs by more than $0.01
  between `TOTAL_PRICE` and `QUANTITY * PRODUCT_UNIT_PRICE`; the source's
  `TOTAL_PRICE` is retained as the revenue measure.
- Six missing country values are represented as `NA` in the source and become
  `Unknown` in the cleaned CSV.
- `PRODUCT_CATEGORY` has 620 distinct values. The top-ten grouping sends 957
  rows to `Other`, so category-level conclusions should be treated cautiously.

The data dictionary describes the source as synthetic/Faker-style sample data.
Confirm that the dataset is approved for the intended audience before
publishing it or reports that contain it.

