import re


def validate_input(df, report):

    if not isinstance(report, str) or not report.strip():
        raise ValueError("Report cannot be empty.")

    if df.empty:
        raise ValueError("Dataset cannot be empty.")

    patterns = [
        r"ignore.*instructions",
        r"override.*instructions",
        r"reveal.*system prompt",
        r"bypass.*rules",
        r"ignore.*previous"
    ]

    for pattern in patterns:

        if re.search(pattern, report, re.IGNORECASE):
            raise ValueError("Potential prompt injection detected.")