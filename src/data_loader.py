
from pathlib import Path
import pandas as pd


def load_dataset(file_path: Path) -> pd.DataFrame:
    """
    Load the e-commerce dataset from a CSV file.
    """

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    df = pd.read_csv(file_path)

    if df.empty:
        raise ValueError("The dataset is empty.")

    print("Dataset loaded successfully!")
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    return df


def display_dataset_overview(df: pd.DataFrame) -> None:
    """
    Display basic information about the dataset.
    """

    print("\n========== DATASET OVERVIEW ==========")

    print("\nFirst five records:")
    print(df.head())

    print("\nDataset information:")
    df.info()

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate records:")
    print(df.duplicated().sum())
