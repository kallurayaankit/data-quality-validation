import os
import pandas as pd
import pytest

@pytest.fixture
def user_data():
    """Load the CSV file into a Pandas DataFrame."""
    csv_path = os.path.join("data", "sample_users.csv")
    df = pd.read_csv(csv_path)
    return df

def test_user_data_quality(user_data):
    """Validate the user data against quality rules."""
    failures = []

    # 1. Check for null values in critical columns
    for col in ["id", "email"]:
        null_count = user_data[col].isnull().sum()
        if null_count > 0:
            failures.append(f"Column '{col}' has {null_count} null values")

    # 2. Check for unique IDs
    if user_data["id"].duplicated().any():
        dupes = user_data["id"].duplicated().sum()
        failures.append(f"Column 'id' has {dupes} duplicate values")

    # 3. Check age range (0-120)
    if (user_data["age"] < 0).any():
        negative_count = (user_data["age"] < 0).sum()
        failures.append(f"Column 'age' has {negative_count} negative values")
    if (user_data["age"] > 120).any():
        over_count = (user_data["age"] > 120).sum()
        failures.append(f"Column 'age' has {over_count} values over 120")

    # If any checks failed, create a report and fail the test
    if failures:
        os.makedirs("reports", exist_ok=True)
        with open("reports/validation_errors.txt", "w") as f:
            f.write("\n".join(failures))
        pytest.fail("Data quality checks failed:\n" + "\n".join(failures))