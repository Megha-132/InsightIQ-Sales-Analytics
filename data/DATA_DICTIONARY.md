Source: https://github.com/kimanikevin254/sample_csv_data
# Data Dictionary — InsightIQ (`sales_raw.csv`)

- **Rows / Columns:** 1,000 rows × 41 columns
- **Grain:** 1 row = 1 order/transaction record (`ID` is unique across all 1,000 rows)
- **Duplicates:** 0 exact duplicate rows
- **Data Quality Notes:** Synthetic/Faker-style e-commerce dataset. `PRODUCT_CATEGORY` has 620 distinct values (high cardinality), `TOTAL_PRICE` is not strictly `QUANTITY * PRODUCT_UNIT_PRICE`, and geographic fields mix US states with international country codes.

## Columns

| Column | Type | Description | Nulls / Notes |
| --- | --- | --- | --- |
| `CREATED_AT` | datetime | Order creation timestamp | 0 nulls |
| `ID` | string (UUID) | Unique order identifier | 0 nulls; 1,000 unique |
| `MERCHANT_ID` | int | Merchant identifier | 0 nulls; range 1–999 |
| `CUSTOMER_ID` | int | Customer identifier | 0 nulls; range 153–999,940 |
| `PRODUCT_ID` | int | Product identifier | 0 nulls; range 1–1,000 |
| `QUANTITY` | int | Units ordered | 0 nulls; mean 5.63, range 1–10 |
| `CHANNEL` | string | Acquisition channel (`REDDIT`, `INSTAGRAM`, `TWITTER`, `FACEBOOK`) | 0 nulls |
| `DEVICE` | string | Ordering device (`MOBILE`, `TABLET`, `DESKTOP`) | 0 nulls |
| `CAMPAIGN_TYPE` | string | Marketing campaign (`SPONSORSHIP`, `SALE`, `PARTNERSHIP`) | 0 nulls |
| `STATUS` | string | Fulfillment status (`PROCESSING`, `DELIVERED`, `SHIPPED`) | 0 nulls |
| `GENERATED_AT` | datetime | Record generation timestamp | 0 nulls |
| `PRODUCT_CREATED_AT` | datetime | Product creation timestamp | 0 nulls |
| `PRODUCT_NAME` | string | Product title | 0 nulls |
| `PRODUCT_ISBN` | string | Product ISBN-like code | 0 nulls |
| `PRODUCT_BRAND_NAME` | string | Brand name | 0 nulls; 503 unique |
| `PRODUCT_BRAND_MANUFACTURER` | string | Manufacturer name | 0 nulls; 504 unique |
| `PRODUCT_CATEGORY` | string | Product category label | 0 nulls; 620 unique (noisy) |
| `PRODUCT_GIFT_WRAPPABLE` | string | Gift wrap flag (`Y` / `N`) | 0 nulls |
| `PRODUCT_RETURN_POLICY_DAYS` | int | Return window in days | 0 nulls; range 1–60 |
| `PRODUCT_COUNTRY_OF_ORIGIN` | string | Product origin country code | 4 nulls |
| `PRODUCT_RATING_AVERAGE` | float | Average product rating | 0 nulls; ~1.01–5.00 |
| `PRODUCT_UNIT_PRICE` | float | Unit price | 0 nulls; mean 56.62, range 10.05–99.97 |
| `TOTAL_PRICE` | float | Order total revenue | 0 nulls; mean 500.57, range 10.00–998.65 |
| `CUSTOMER_CREATED_AT` | datetime | Customer signup timestamp | 0 nulls |
| `CUSTOMER_NAME` | string | Customer full name | 0 nulls |
| `CUSTOMER_CONTACT_EMAIL` | string | Customer email | 0 nulls |
| `CUSTOMER_STREET_ADDRESS` | string | Customer street address | 0 nulls |
| `CUSTOMER_CITY` | string | Customer city | 0 nulls |
| `CUSTOMER_STATE` | string | Customer state (50 US states) | 0 nulls |
| `CUSTOMER_ZIPCODE` | int | Customer postal/ZIP code | 0 nulls |
| `CUSTOMER_COUNTRY_CODE` | string | Customer country code | 2 nulls |
| `MERCHANT_CREATED_AT` | datetime | Merchant onboarding timestamp | 0 nulls |
| `MERCHANT_NAME` | string | Merchant business name | 0 nulls |
| `MERCHANT_CONTACT_NAME` | string | Merchant contact person | 0 nulls |
| `MERCHANT_CONTACT_EMAIL` | string | Merchant contact email | 0 nulls |
| `MERCHANT_STREET_ADDRESS` | string | Merchant street address | 0 nulls |
| `MERCHANT_CITY` | string | Merchant city | 0 nulls |
| `MERCHANT_STATE` | string | Merchant state | 0 nulls |
| `MERCHANT_ZIPCODE` | int | Merchant postal/ZIP code | 0 nulls |
| `MERCHANT_COUNTRY` | string | Merchant country name | 0 nulls |
| `TRANSFORMED_AT` | datetime | ETL transformation timestamp | 0 nulls |