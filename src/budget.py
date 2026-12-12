MAX_REPORT_LENGTH = 5000
MAX_OUTPUT_TOKENS = 1024
MAX_ATTEMPTS = 2


def validate_budget(report):

    if len(report) > MAX_REPORT_LENGTH:
        raise ValueError("Report exceeds the input budget.")