from pathlib import Path

import pandas as pd


DATE_COLUMNS = (
    "CREATED_AT",
    "GENERATED_AT",
    "PRODUCT_CREATED_AT",
    "CUSTOMER_CREATED_AT",
    "MERCHANT_CREATED_AT",
    "TRANSFORMED_AT",
)
COUNTRY_COLUMNS = ("PRODUCT_COUNTRY_OF_ORIGIN", "CUSTOMER_COUNTRY_CODE")
TOP_CATEGORY_COUNT = 10

REGION_STATES = {
    "Northeast": (
        "Connecticut",
        "Maine",
        "Massachusetts",
        "New Hampshire",
        "Rhode Island",
        "Vermont",
        "New Jersey",
        "New York",
        "Pennsylvania",
    ),
    "Midwest": (
        "Illinois",
        "Indiana",
        "Michigan",
        "Ohio",
        "Wisconsin",
        "Iowa",
        "Kansas",
        "Minnesota",
        "Missouri",
        "Nebraska",
        "North Dakota",
        "South Dakota",
    ),
    "South": (
        "Delaware",
        "Florida",
        "Georgia",
        "Maryland",
        "North Carolina",
        "South Carolina",
        "Virginia",
        "West Virginia",
        "Alabama",
        "Kentucky",
        "Mississippi",
        "Tennessee",
        "Arkansas",
        "Louisiana",
        "Oklahoma",
        "Texas",
    ),
    "West": (
        "Alaska",
        "Arizona",
        "California",
        "Colorado",
        "Hawaii",
        "Idaho",
        "Montana",
        "Nevada",
        "New Mexico",
        "Oregon",
        "Utah",
        "Washington",
        "Wyoming",
    ),
}


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]
    input_path = project_root / "data" / "raw" / "sales_raw.csv"
    output_path = project_root / "data" / "processed" / "sales_clean.csv"

    df = pd.read_csv(input_path)
    required_columns = {
        *DATE_COLUMNS,
        *COUNTRY_COLUMNS,
        "ID",
        "CUSTOMER_ID",
        "QUANTITY",
        "PRODUCT_UNIT_PRICE",
        "TOTAL_PRICE",
        "CUSTOMER_STATE",
        "PRODUCT_CATEGORY",
    }
    missing_columns = required_columns.difference(df.columns)
    if missing_columns:
        raise ValueError(f"CSV is missing required columns: {sorted(missing_columns)}")

    for column in DATE_COLUMNS:
        df[column] = pd.to_datetime(df[column], errors="coerce")

    print(f"Shape: {df.shape}")
    print("\nData types:")
    print(df.dtypes.to_string())
    print("\nMissing values by column:")
    print(df.isna().sum().to_string())
    print(f"\nExact duplicate rows: {df.duplicated().sum()}")
    print(
        "CREATED_AT date range: "
        f"{df['CREATED_AT'].min()} to {df['CREATED_AT'].max()}"
    )
    print("\nSummary statistics:")
    print(df.describe(include="all").to_string())

    expected_price = df["QUANTITY"] * df["PRODUCT_UNIT_PRICE"]
    price_difference = (df["TOTAL_PRICE"] - expected_price).abs()
    print(f"\nUnique ID values: {df['ID'].nunique(dropna=True)}")
    print(f"Unique CUSTOMER_ID values: {df['CUSTOMER_ID'].nunique(dropna=True)}")
    print(
        "Rows where TOTAL_PRICE differs from QUANTITY * PRODUCT_UNIT_PRICE "
        f"by more than $0.01: {price_difference.gt(0.01).sum()}"
    )
    print(f"Maximum absolute price difference: {price_difference.max():.2f}")

    state_to_region = {
        state: region
        for region, states in REGION_STATES.items()
        for state in states
    }
    df["REGION"] = (
        df["CUSTOMER_STATE"]
        .astype("string")
        .str.strip()
        .str.title()
        .map(state_to_region)
        .fillna("Other")
    )
    df["ORDER_MONTH"] = df["CREATED_AT"].dt.strftime("%Y-%m")

    missing_country_cells = int(df[list(COUNTRY_COLUMNS)].isna().sum().sum())
    df[list(COUNTRY_COLUMNS)] = df[list(COUNTRY_COLUMNS)].fillna("Unknown")
    top_categories = (
        df["PRODUCT_CATEGORY"].value_counts().head(TOP_CATEGORY_COUNT).index
    )
    df["PRODUCT_CATEGORY_GROUP"] = (
        df["PRODUCT_CATEGORY"]
        .where(df["PRODUCT_CATEGORY"].isin(top_categories), "Other")
        .fillna("Other")
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"\nMissing country cells filled: {missing_country_cells}")
    print(f"Top product categories retained: {len(top_categories)}")
    print(f"Cleaned CSV saved to: {output_path}")


if __name__ == "__main__":
    main()
