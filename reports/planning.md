# InsightIQ — Week 1 Project Plan

## Status

Data preparation and the initial Power BI draft are complete. Deployment,
project sharing, and internship submission remain Week 1 tasks.

## Business Problem
Sales and marketing leaders need a unified view of order performance across channels, devices, campaigns, fulfillment statuses, and regions—while flagging synthetic/noisy fields before building executive forecasts.

## Business Questions
1. How does monthly order revenue (`TOTAL_PRICE`) trend over time across `CREATED_AT`?
2. Which `CHANNEL`, `DEVICE`, and `CAMPAIGN_TYPE` combinations drive the highest revenue and order volume?
3. How do orders and revenue distribute across `CUSTOMER_STATE` / regions and `STATUS` (`PROCESSING`, `SHIPPED`, `DELIVERED`)?
4. How do `PRODUCT_CATEGORY` values behave, and do we need to group/clean high-cardinality categories before Power BI reporting?
5. Are there pricing or location inconsistencies (`TOTAL_PRICE` vs. `QUANTITY * PRODUCT_UNIT_PRICE`, `CUSTOMER_STATE` vs. `CUSTOMER_COUNTRY_CODE`, and 6 missing values) that affect KPIs?

## Week 1 Deliverables

### Completed
- Repository setup, data dictionary, and project documentation.
- Python data-quality check and cleaned CSV export.
- Power BI draft with Revenue, Orders, and Customers KPI cards; Sales Trend,
  Category Sales, and Region Sales charts, saved as a PBIX report.
- PNG screenshot of the report saved in `reports/`.

### Remaining
- Deploy the approved prototype using Streamlit Community Cloud or Render.
- Prepare and publish the LinkedIn showcase with screenshots.
- Submit project links and a 30–150 word summary to the internship portal.

## Core KPIs
- **Total Revenue:** Sum of `TOTAL_PRICE` (baseline: ~$500,572.71 across 1,000 rows)
- **Orders:** Count of distinct `ID` (1,000)
- **Customers:** Count of distinct `CUSTOMER_ID` (1,000)
- **Avg. Order Value / Rating:** Mean `TOTAL_PRICE` (~500.57) and mean `PRODUCT_RATING_AVERAGE` (~3.06)

## Week 1 Data-Quality Findings

- 1,000 rows; 1,000 unique order IDs; 1,000 unique customer IDs; no exact
  duplicate rows.
- Six missing country cells are represented by `NA` in the source: four in
  `PRODUCT_COUNTRY_OF_ORIGIN` and two in `CUSTOMER_COUNTRY_CODE`. They are
  filled with `Unknown` in the cleaned export.
- All 1,000 rows differ by more than $0.01 between `TOTAL_PRICE` and
  `QUANTITY * PRODUCT_UNIT_PRICE`. The report uses `TOTAL_PRICE` for revenue;
  the discrepancy is retained as a data-quality finding, not corrected.
- `PRODUCT_CATEGORY` has 620 distinct values. Grouping the ten most frequent
  labels leaves 957 rows in `Other`, limiting the usefulness of the current
  category chart.

