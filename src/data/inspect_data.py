from pathlib import Path
import pandas as pd

def inspect_data():
    PROJECT_ROOT=Path(__file__).resolve().parents[2]
    # resolve() gives you the full, normalized absolute path.

    # Step 2: Define raw dataset location
    DATA_PATH=(
        PROJECT_ROOT
        / "data"
        / "raw"
        / "california_housing.csv"
    )
    # PROJECT_ROOT is a Path object.
    # Python's / operator is overloaded by pathlib to join directory names and filenames.

    # Step 3 : Check whether the dataset exists

    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

    df = pd.read_csv(DATA_PATH)

    print("\n===Dataset Overview===")
    print("Dataset Shape : ")
    print(df.shape)
    print("\nColumn Names")
    print(df.columns.to_list())
    # Index object

    print("\nFirst 5 records")
    print(df.head(5))

    print("\n========== DATA QUALITY ==========")

    print("\nDataset Information:")
    df.info()
    print('\nMissing Values')
    print(df.isnull().sum())
    print("\nDuplicate Records")
    print(df.duplicated().sum())


     # Step 7: Statistical summary
    print("\n========== STATISTICAL SUMMARY ==========")
    print(df.describe())

if __name__ == "__main__":
    inspect_data()

