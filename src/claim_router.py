import pandas as pd

from claim_extractor import extract_claims

from statistical_verifier import (
    verify_statistic,
    verify_percentage_change,
    verify_correlation
)

from ml_verifier import (
    verify_classification_metric,
    verify_regression_metric
)

from causal_verifier import detect_causal_claim
from guardrails import validate_input
from circuit_breaker import CircuitBreaker
from observability import logger

breaker = CircuitBreaker()

def route_claim(df, claim):

    if claim.claim_type == "statistical":

        result = verify_statistic(
            df, claim.column,
            claim.operation, claim.claimed_value
        )

    elif claim.claim_type == "percentage_change":

        result = verify_percentage_change(
            df, claim.column, claim.reference_column,
            claim.start_value, claim.end_value,
            claim.claimed_value
        )

    elif claim.claim_type == "correlation":

        result = verify_correlation(
            df, claim.column, claim.column2,
            claim.claimed_direction
        )

    elif claim.claim_type == "classification":

        result = verify_classification_metric(
            df, claim.actual_column, claim.predicted_column,
            claim.metric, claim.claimed_value
        )

    elif claim.claim_type == "regression":

        result = verify_regression_metric(
            df, claim.actual_column, claim.predicted_column,
            claim.metric, claim.claimed_value
        )

    elif claim.claim_type == "causal":

        result = {
            "status": "Requires Review",
            "reason": "Causal claims require additional evidence."
        }

    else:

        result = {
            "status": "Unsupported"
        }

    result["claim"] = claim.claim

    return result

def verify_report(df, report):
    try:
        validate_input(df, report)

    except ValueError as e:

        return {
            "status": "Rejected",
            "message": str(e)
        }

    if not breaker.allow_request():

        return {
            "status": "Unavailable",
            "message": "Circuit breaker is open. Try again later."
        }

    try:
        extracted = extract_claims(
            report, df.columns.tolist()
        )

        breaker.record_success()

    except Exception as e:
        logger.error(f"Claim extraction failed: {type(e).__name__}")

        if not isinstance(e, ValueError):
            breaker.record_failure()

        return {
            "status": "Failed",
            "error": type(e).__name__,
            "message": "Unable to extract claims."
        }

    results = []

    for claim in extracted.claims:

        try:
            results.append(route_claim(df, claim))

        except Exception as e:
            logger.error(f"Verification failed: {type(e).__name__}")

            results.append({
                "claim": claim.claim,
                "status": "Verification Failed",
                "error": type(e).__name__
            })

    for result in results:
        logger.info(
            f"Verification status: {result['status']}"
            )

    return {
        "status": "Completed",
        "results": results
    }

if __name__ == "__main__":

    import json

    df = pd.read_csv("data/sales_data.csv")

    with open("data/sales_report.txt", "r") as file:
        report = file.read()

    result = verify_report(df, report)

    print(json.dumps(result, indent=4))

    with open("evaluation/sales_results.json", "w") as file:
        json.dump(result, file, indent=4)