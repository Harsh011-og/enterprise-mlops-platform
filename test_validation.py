
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent

SOURCE_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "california_housing.csv"
)

TEST_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "california_housing_test.csv"
)

# Load original dataset
df = pd.read_csv(SOURCE_PATH)

# Introduce an artificial missing value
df.loc[0, "MedInc"] = None

# Save temporary corrupted dataset
df.to_csv(TEST_PATH, index=False)

print("Temporary corrupted dataset created!")
print("Missing values:", df.isnull().sum().sum())
print("File:", TEST_PATH)