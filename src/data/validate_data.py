from pathlib import Path
import pandas as pd

def validate():

    PROJECT_ROOT=Path(__file__).resolve().parents[2]
    DATA_PATH = (
        PROJECT_ROOT/"data"/"raw"/"california_housing_test.csv"
    )

    # Check 1: Check for File existence
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    df = pd.read_csv(DATA_PATH)
    print("Starting data validation...\n")

    # 2. Check dataset columns
    required_columns = [
        "MedInc",
        "HouseAge",
        "AveRooms",
        "AveBedrms",
        "Population",
        "AveOccup",
        "Latitude",
        "Longitude",
        "MedHouseVal"
    ]

    missing_columns=[
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    print("1. Required columns check passed!")

     # 3. Check missing values
    if df.isnull().sum().any():
        raise ValueError("Missing values found!")

    print("2. Missing values: passed")

    # Check 4: Duplicate records
    if df.duplicated().any():
        raise ValueError("Dataset contains duplicate records!")

    print("3. Duplicate records check passed!")


    # Check 5: Numeric data types

    if not df[required_columns].select_dtypes(include="number").columns.equals(df[required_columns].columns):
        raise ValueError("Some columns are not numeric|")

    print("4. Data type check passed")

    # Another method
    # non_numeric_columns = [
    #     col for col in required_columns
    #     if not pd.api.types.is_numeric_dtype(df[col])
    # ]
    
    # 6. Check infinite or invalid numeric values
    if not df[required_columns].map(
        lambda value: pd.notna(value) and abs(value) != float("inf")
    ).all().all():
        raise ValueError("Invalid numeric values found!")

    print("5. Numeric values: PASSED")

    # Check 7: Invalid target values
    if (df["MedHouseVal"] <= 0).any():
        raise ValueError("Invalid target values found!")

    print("6. Target value check passed!")

    print("\nAll data validation checks passed!")
    print(f"Validated dataset shape: {df.shape}")

if __name__ == "__main__":
    validate()
