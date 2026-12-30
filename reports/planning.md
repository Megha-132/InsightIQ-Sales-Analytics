# InsightIQ — Week 1 Project Planning Document

## Business Problem
Sales and marketing leaders need a unified view of order performance across channels, devices, campaigns, fulfillment statuses, and regions—while flagging synthetic/noisy fields before building executive forecasts.

## 5 Business Questions
1. How does monthly order revenue (`TOTAL_PRICE`) trend over time across `CREATED_AT`?
2. Which `CHANNEL`, `DEVICE`, and `CAMPAIGN_TYPE` combinations drive the highest revenue and order volume?
3. How do orders and revenue distribute across `CUSTOMER_STATE` / regions and `STATUS` (`PROCESSING`, `SHIPPED`, `DELIVERED`)?
4. How do `PRODUCT_CATEGORY` values behave, and do we need to group/clean high-cardinality categories before Power BI reporting?
5. Are there pricing or location inconsistencies (`TOTAL_PRICE` vs. `QUANTITY * PRODUCT_UNIT_PRICE`, `CUSTOMER_STATE` vs. `CUSTOMER_COUNTRY_CODE`, and 6 missing values) that affect KPIs?

## Core KPIs
- **Total Revenue:** Sum of `TOTAL_PRICE` (baseline: ~500,572.71 across 1,000 rows)
- **Orders:** Count of distinct `ID` (1,000)
- **Customers:** Count of distinct `CUSTOMER_ID` (and note potential name/email collisions)
- **Avg. Order Value / Rating:** Mean `TOTAL_PRICE` (~500.57) and mean `PRODUCT_RATING_AVERAGE` (~3.06)

## Project Timeline
- **Week 1 (Current):** Repo & tool setup, data dictionary, planning doc, Python quality check, initial Power BI prototype.
- **Week 2:** Timestamp parsing, missing-value handling, category/geo standardization, EDA & customer/channel segmentation.
- **Final Deliverable:** Polished Power BI report (`.pbix`), deployed prototype (Streamlit/Render), LinkedIn showcase, and final submission.