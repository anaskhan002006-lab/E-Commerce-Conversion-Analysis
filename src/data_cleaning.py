
import pandas as pd


REQUIRED_COLUMNS = [
    "Administrative",
    "Administrative_Duration",
    "Informational",
    "Informational_Duration",
    "ProductRelated",
    "ProductRelated_Duration",
    "BounceRates",
    "ExitRates",
    "PageValues",
    "SpecialDay",
    "Month",
    "OperatingSystems",
    "Browser",
    "Region",
    "TrafficType",
    "VisitorType",
    "Weekend",
    "Revenue",
]


def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """
    Validate and clean the e-commerce dataset.
    """

    print("\n========== DATA CLEANING ==========")

    cleaned_df = df.copy()

    # Standardize column names
    cleaned_df.columns = cleaned_df.columns.str.strip()

    # Validate required columns
    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in cleaned_df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # Check missing values
    missing_before = cleaned_df.isnull().sum().sum()

    print(f"Missing values found: {missing_before}")

    # Remove duplicate records
    duplicates_before = cleaned_df.duplicated().sum()

    cleaned_df = cleaned_df.drop_duplicates().copy()

    # Validate Revenue
    if not cleaned_df["Revenue"].isin([True, False]).all():
        raise ValueError(
            "Revenue column contains unexpected values."
        )

    # Validate numeric columns
    numeric_columns = [
        "Administrative",
        "Administrative_Duration",
        "Informational",
        "Informational_Duration",
        "ProductRelated",
        "ProductRelated_Duration",
        "BounceRates",
        "ExitRates",
        "PageValues",
        "SpecialDay",
        "OperatingSystems",
        "Browser",
        "Region",
        "TrafficType",
    ]

    for column in numeric_columns:
        cleaned_df[column] = pd.to_numeric(
            cleaned_df[column],
            errors="raise"
        )

    print(f"Duplicate rows removed: {duplicates_before}")
    print(f"Rows after cleaning: {len(cleaned_df)}")

    return cleaned_df
