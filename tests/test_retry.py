import sys
import httpx2 as httpx

sys.path.insert(0, "src")

from unittest.mock import patch
from openai import APIConnectionError
from claim_extractor import extract_claims
from budget import MAX_ATTEMPTS

request = httpx.Request(
    "POST",
    "http://localhost:1235/v1/chat/completions"
)

with patch(
    "claim_extractor.client.chat.completions.create",
    side_effect=APIConnectionError(request=request)
) as mock_api:

    try:
        extract_claims(
            "Total sales were $228,000.",
            ["sales"]
        )

    except APIConnectionError:
        print("API failure handled.")

    print("Expected attempts:", MAX_ATTEMPTS)
    print("Actual attempts:", mock_api.call_count)

    assert mock_api.call_count == MAX_ATTEMPTS

    print("Retry mechanism: PASS")