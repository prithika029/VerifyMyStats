import sys
import pandas as pd

sys.path.insert(0, "src")

from ml_verifier import (
    verify_classification_metric,
    verify_regression_metric
)

df = pd.read_csv("data/classification_data.csv")

claims = {
    "accuracy": 0.80,
    "precision": 0.90,
    "recall": 0.80,
    "f1": 0.85
}

print("CLASSIFICATION RESULTS")

for metric, value in claims.items():

    result = verify_classification_metric(
        df, "actual", "predicted", metric, value
    )

    print(result)

df = pd.read_csv("data/regression_data.csv")

claims = {
    "mae": 10,
    "mse": 120,
    "rmse": 10,
    "r2": 0.95
}

print("\nREGRESSION RESULTS")

for metric, value in claims.items():

    result = verify_regression_metric(
        df, "actual", "predicted", metric, value
    )

    print(result)