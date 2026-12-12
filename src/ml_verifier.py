import pandas as pd
import math

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    mean_absolute_error,
    mean_squared_error,
    root_mean_squared_error,
    r2_score
)

def calculate_classification_metric(df, actual_column,
                                    predicted_column, metric):

    if actual_column not in df.columns or predicted_column not in df.columns:
        raise ValueError("Column not found")

    y_true = df[actual_column]
    y_pred = df[predicted_column]

    if y_true.isna().any() or y_pred.isna().any():
        raise ValueError("Labels contain missing values")

    if not y_true.isin([0, 1]).all() or not y_pred.isin([0, 1]).all():
        raise ValueError("Only binary labels 0 and 1 are supported")

    operations = {
        "accuracy": accuracy_score,
        "precision": precision_score,
        "recall": recall_score,
        "f1": f1_score
    }

    if metric not in operations:
        raise ValueError("Unsupported classification metric")

    result = float(operations[metric](y_true, y_pred))

    if not math.isfinite(result):
        raise ValueError("Invalid metric result")

    return result

def verify_classification_metric(df, actual_column,
                                 predicted_column, metric,
                                 claimed_value, tolerance=0.01):

    if not math.isfinite(claimed_value) or not 0 <= claimed_value <= 1:
        raise ValueError("Claimed metric must be between 0 and 1")

    actual_value = calculate_classification_metric(
        df, actual_column, predicted_column, metric
    )

    difference = abs(actual_value - claimed_value)

    return {
        "metric": metric,
        "actual_column": actual_column,
        "predicted_column": predicted_column,
        "claimed_value": claimed_value,
        "actual_value": actual_value,
        "difference": difference,
        "status": "Verified" if difference <= tolerance else "Incorrect"
    }

def calculate_regression_metric(df, actual_column,
                                predicted_column, metric):

    if actual_column not in df.columns or predicted_column not in df.columns:
        raise ValueError("Column not found")

    y_true = df[actual_column]
    y_pred = df[predicted_column]

    for column in [y_true, y_pred]:

        if not pd.api.types.is_numeric_dtype(column):
            raise ValueError("Column must contain numerical data")

        if not column.map(math.isfinite).all():
            raise ValueError("Column contains invalid or missing values")

    operations = {
        "mae": mean_absolute_error,
        "mse": mean_squared_error,
        "rmse": root_mean_squared_error,
        "r2": r2_score
    }

    if metric not in operations:
        raise ValueError("Unsupported regression metric")

    result = float(operations[metric](y_true, y_pred))

    if not math.isfinite(result):
        raise ValueError("Invalid metric result")

    return result

def verify_regression_metric(df, actual_column,
                             predicted_column, metric,
                             claimed_value, tolerance=0.01):

    if not math.isfinite(claimed_value):
        raise ValueError("Invalid claimed value")

    actual_value = calculate_regression_metric(
        df, actual_column, predicted_column, metric
    )

    difference = abs(actual_value - claimed_value)

    return {
        "metric": metric,
        "actual_column": actual_column,
        "predicted_column": predicted_column,
        "claimed_value": claimed_value,
        "actual_value": actual_value,
        "difference": difference,
        "status": "Verified" if difference <= tolerance else "Incorrect"
    }


if __name__ == "__main__":

    df = pd.read_csv("data/regression_data.csv")

    claims = {
        "mae": 10,
        "mse": 120,
        "rmse": 10,
        "r2": 0.95
    }

    for metric, claimed_value in claims.items():

        print(verify_regression_metric(
            df, "actual", "predicted", metric, claimed_value
        ))