import pandas as pd
import math


def calculate_statistic(df, column, operation):

    if column not in df.columns:
        raise ValueError(f"Column '{column}' not found")

    if not pd.api.types.is_numeric_dtype(df[column]):
        raise ValueError("Column must contain numerical data")

    operations = {
        "sum": df[column].sum,
        "mean": df[column].mean,
        "median": df[column].median,
        "min": df[column].min,
        "max": df[column].max,
        "std": df[column].std,
        "count": df[column].count
    }

    if operation not in operations:
        raise ValueError("Unsupported statistical operation")

    result = float(operations[operation]())

    if not math.isfinite(result):
        raise ValueError("Invalid statistical result")

    return result

def verify_statistic(df, column, operation, claimed_value, tolerance=0.01):

    actual_value = calculate_statistic(df, column, operation)

    difference = abs(actual_value - claimed_value)

    if difference <= tolerance:
        status = "Verified"
    else:
        status = "Incorrect"

    return {
        "column": column,
        "operation": operation,
        "claimed_value": claimed_value,
        "actual_value": actual_value,
        "difference": difference,
        "status": status
    }

def calculate_percentage_change(df, column, reference_column,
                                start_value, end_value):

    if column not in df.columns or reference_column not in df.columns:
        raise ValueError("Column not found")

    if not pd.api.types.is_numeric_dtype(df[column]):
        raise ValueError("Column must contain numerical data")

    start = df.loc[df[reference_column] == start_value, column]
    end = df.loc[df[reference_column] == end_value, column]

    if len(start) != 1 or len(end) != 1:
        raise ValueError("Reference values must match exactly one row")

    start = float(start.iloc[0])
    end = float(end.iloc[0])

    if start == 0:
        raise ValueError("Starting value cannot be zero")

    result = ((end - start) / start) * 100

    if not math.isfinite(result):
        raise ValueError("Invalid percentage change result")

    return result

def calculate_correlation(df, column1, column2):

    for column in [column1, column2]:

        if column not in df.columns:
            raise ValueError(f"Column '{column}' not found")

        if not pd.api.types.is_numeric_dtype(df[column]):
            raise ValueError("Column must contain numerical data")

    result = df[column1].corr(df[column2])

    if not math.isfinite(result):
        raise ValueError("Invalid correlation result")

    return float(result)

def verify_percentage_change(df, column, reference_column,
                             start_value, end_value,
                             claimed_value, tolerance=0.01):

    actual_value = calculate_percentage_change(
        df, column, reference_column, start_value, end_value
    )

    difference = abs(actual_value - claimed_value)

    return {
        "column": column,
        "operation": "percentage_change",
        "reference_column": reference_column,
        "start_value": start_value,
        "end_value": end_value,
        "claimed_value": claimed_value,
        "actual_value": actual_value,
        "difference": difference,
        "status": "Verified" if difference <= tolerance else "Incorrect"
    }

def verify_correlation(df, column1, column2, claimed_direction):

    if claimed_direction not in ["positive", "negative", "zero"]:
        raise ValueError("Invalid correlation direction")

    actual_value = calculate_correlation(df, column1, column2)

    if abs(actual_value) <= 0.01:
        actual_direction = "zero"
    elif actual_value > 0:
        actual_direction = "positive"
    else:
        actual_direction = "negative"

    return {
        "columns": [column1, column2],
        "operation": "correlation",
        "claimed_direction": claimed_direction,
        "actual_value": actual_value,
        "actual_direction": actual_direction,
        "status": "Verified" if claimed_direction == actual_direction else "Incorrect"
    }

if __name__ == "__main__":

    df = pd.read_csv("data/sales_data.csv")

    print(verify_percentage_change(
        df, "sales", "month", "January", "December", 220))

    print(verify_percentage_change(
        df, "sales", "month", "July", "August", -10))

    print(verify_correlation(
        df, "advertising", "sales", "positive"))