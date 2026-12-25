# Our script will perform four tasks:
# 1. Download the dataset.
# 2. Convert it into a pandas DataFrame.
# 3. Add the target column.
# 4. Save it inside our project's data/raw/ directory.

from pathlib import Path

import pandas as pd
from sklearn.datasets import fetch_california_housing


def download_data():

    # Step 1: Identify the project root directory
    PROJECT_ROOT = Path(__file__).resolve().parents[2]

    # Step 2: Define the raw data directory
    RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw"

    # Step 3: Create the directory if it does not exist
    RAW_DATA_PATH.mkdir(parents=True, exist_ok=True)

    # Step 4: Download the California Housing dataset
    print("Downloading California Housing dataset...")

    housing = fetch_california_housing()

    # Step 5: Convert input features into a DataFrame
    df = pd.DataFrame(
        housing.data,
        columns=housing.feature_names
    )

    # Step 6: Add the target variable
    df["MedHouseVal"] = housing.target

    # Step 7: Define the output CSV path
    output_file = RAW_DATA_PATH / "california_housing.csv"

    # Step 8: Save the dataset
    df.to_csv(output_file, index=False)

    # Step 9: Display confirmation
    print("Dataset downloaded successfully!")
    print(f"Dataset shape: {df.shape}")
    print(f"Saved at: {output_file}")


if __name__ == "__main__":
    download_data()
