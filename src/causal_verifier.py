import re


def detect_causal_claim(claim):

    causal_patterns = [
        r"\bcauses?\b",
        r"\bcaused\b",
        r"\bleads? to\b",
        r"\bled to\b",
        r"\bresults? in\b",
        r"\bresulted in\b",
        r"\bdue to\b",
        r"\bbecause of\b",
        r"\bresponsible for\b",
        r"\bdrives?\b",
        r"\bdriven by\b"
    ]

    for pattern in causal_patterns:

        if re.search(pattern, claim, re.IGNORECASE):

            return {
                "claim": claim,
                "claim_type": "Potential causal claim",
                "status": "Requires Review",
                "reason": "Causation cannot be established from correlation alone."
            }

    return {
        "claim": claim,
        "claim_type": "No causal pattern detected",
        "status": "No Causal Flag"
    }

if __name__ == "__main__":

    claims = [
        "Advertising expenditure and sales are positively correlated.",
        "Increased advertising expenditure caused an increase in sales.",
        "Higher advertising expenditure leads to higher sales.",
        "Sales increased by 220%."
    ]

    for claim in claims:
        print(detect_causal_claim(claim))