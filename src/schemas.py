from pydantic import BaseModel, ConfigDict, model_validator
from typing import Literal, Optional, List

class Claim(BaseModel):

    model_config = ConfigDict(extra="forbid", allow_inf_nan=False)

    claim: str

    claim_type: Literal[
        "statistical",
        "percentage_change",
        "correlation",
        "classification",
        "regression",
        "causal",
        "unsupported"
    ]

    column: Optional[str] = None
    column2: Optional[str] = None

    operation: Optional[Literal[
        "sum", "mean", "median", "min",
        "max", "std", "count"
    ]] = None

    claimed_value: Optional[float] = None

    reference_column: Optional[str] = None
    start_value: Optional[str | int | float] = None
    end_value: Optional[str | int | float] = None

    claimed_direction: Optional[Literal[
        "positive", "negative", "zero"
    ]] = None

    actual_column: Optional[str] = None
    predicted_column: Optional[str] = None

    metric: Optional[Literal[
        "accuracy", "precision", "recall", "f1",
        "mae", "mse", "rmse", "r2"
    ]] = None

    @model_validator(mode="after")
    def validate_required_fields(self):

        required_fields = {
            "statistical": [
                "column", "operation", "claimed_value"
            ],
            "percentage_change": [
                "column", "reference_column",
                "start_value", "end_value", "claimed_value"
            ],
            "correlation": [
                "column", "column2", "claimed_direction"
            ],
            "classification": [
                "actual_column", "predicted_column",
                "metric", "claimed_value"
            ],
            "regression": [
                "actual_column", "predicted_column",
                "metric", "claimed_value"
            ]
        }

        for field in required_fields.get(self.claim_type, []):

            if getattr(self, field) is None:
                raise ValueError(
                    f"{field} is required for {self.claim_type}"
                )

        return self

class ClaimList(BaseModel):

    model_config = ConfigDict(extra="forbid")

    claims: List[Claim]

if __name__ == "__main__":

    claim = Claim(
        claim="The average monthly sales were $19,000.",
        claim_type="statistical",
        column="sales",
        operation="mean",
        claimed_value=19000
    )

    print(claim.model_dump_json(
        indent=4,
        exclude_none=True
    ))

