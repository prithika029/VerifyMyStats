# VerifyMyStats

### A Production-Oriented Generative AI Harness for Analytical Claim Verification

## Project Overview

VerifyMyStats is a Generative AI harness designed to verify statistical and machine learning claims against structured datasets. The system combines a Large Language Model (LLM) with deterministic Python verification functions to improve the reliability of AI-assisted analytical reporting.

Instead of relying entirely on an LLM for numerical calculations, the system uses the LLM to extract and classify claims and delegates calculations to specialized verification functions.

## Problem Statement

Generative AI systems can produce analytical reports containing incorrect numerical values, misleading interpretations and unsupported causal claims. These errors can affect business decisions and reduce trust in AI-generated insights.

VerifyMyStats addresses this problem by introducing a verification layer between analytical reports and their underlying datasets.

## Project Objectives

- Verify statistical claims against structured datasets.
- Validate machine learning performance metrics.
- Identify causal claims that require additional evidence.
- Reduce misleading results through deterministic calculations.
- Implement production-oriented reliability and safety mechanisms.
- Evaluate the strengths and limitations of a local LLM.

## Key Features

### Analytical Verification

- Statistical calculations: sum, mean, median, minimum, maximum, standard deviation and count.
- Percentage change verification.
- Pearson correlation verification.
- Classification metrics: accuracy, precision, recall and F1 score.
- Regression metrics: MAE, MSE, RMSE and R².
- Causal claim flagging for human review.

### AI Harness

- Structured JSON output.
- Pydantic schema validation.
- Automatic retries with exponential backoff.
- Input and output budget limits.
- Prompt injection guardrails.
- Circuit breaker.
- Graceful error handling.
- Partial failure recovery.
- Latency and token usage monitoring.
- System logging.

## System Architecture

VerifyMyStats follows a hybrid LLM-deterministic architecture.

The LLM extracts analytical claims from a report. Pydantic validates the structured output, and a Rule-Based Verification Orchestrator routes each claim to the appropriate verification function.

The system returns one of the following claim-level statuses:

| Status | Description |
|---|---|
| Verified | The claim agrees with the calculated result within the defined tolerance. |
| Incorrect | The claim does not agree with the calculated result. |
| Unsupported | The claim cannot be processed reliably. |
| Requires Review | Additional evidence or human review is required. |
| Verification Failed | An error occurred during deterministic verification. |

```mermaid
flowchart TD
    A[CSV Dataset] --> C
    B[Analytical Report] --> C

    subgraph H[AI Harness Layer]
        C[Input Validation and Safety Guardrails]
        C --> D[Circuit Breaker]
        D --> E[Budget Validation]
        E --> F[LLM Claim Extraction]
        F --> G[Pydantic Schema Validation]
        G --> I[Partial Failure Handling]
        F -. Transient API Failure .-> R[Retry Mechanism]
        R --> F
        G -. Unrecoverable Validation Error .-> R
        C -. Invalid Input .-> X[Graceful Error Response]
        D -. Circuit Open .-> X
        E -. Budget Exceeded .-> X
        R -. Attempts Exhausted .-> X
    end

    I --> J[Rule-Based Verification Orchestrator]

    J --> K[Statistical Verification]
    J --> L[ML Verification]
    J --> M[Causal Review]
    J --> U[Unsupported Claim]

    K --> N[Consolidated JSON Results]
    L --> N
    M --> N
    U --> N

    N --> O[Evaluation Results]

    F -.-> P[Observability and Logging]
    R -.-> P
    I -.-> P
    J -.-> P
    X -.-> P

    P --> Q[System Log]
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Qwen3-1.7B | Local LLM for claim extraction |
| Bionic | Local model hosting |
| OpenAI Python SDK | Communication with the local model API |
| Pandas | Data processing and statistical calculations |
| Scikit-learn | Machine learning metric calculations |
| Pydantic | Structured output validation |
| Tenacity | Automatic retry mechanism |
| Python Logging | System observability |
| Unittest Mock | Simulated API failure testing |

## Installation and Setup

### 1. Create a virtual environment

```bash
python -m venv venv
```

### 2. Activate the virtual environment on Windows

```bash
venv\Scripts\activate.bat
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the local LLM

- Install Bionic.
- Download the Qwen3-1.7B-GGUF model.
- Enable the local model API server.
- Configure the server to use port 1235.
- Update the model identifier in `src/claim_extractor.py` to match the installed model.

The application uses the following local API endpoint:

```text
http://localhost:1235/v1
```

### 5. Test the connection

```bash
python src/test_connection.py
```

## Running the Application

Select the dataset and analytical report paths in the main block of `src/claim_router.py`.

For the sales report demonstration, use:

```text
data/sales_data.csv
data/sales_report.txt
```

Run the application from the project root directory:

```bash
python src/claim_router.py
```

The verification results are displayed in JSON format and can be saved in the evaluation directory.

## Example Verification Result

Input claim:

"The total number of orders was 2,300."

Output:

```json
{
    "column": "orders",
    "operation": "sum",
    "claimed_value": 2300.0,
    "actual_value": 2245.0,
    "difference": 55.0,
    "status": "Incorrect"
}
```

## Testing

Run the individual component tests from the project root directory:

```bash
python tests/test_ml_verifier.py
python tests/test_harness.py
python tests/test_retry.py
```

These tests evaluate deterministic calculations, input validation, budget limits, circuit breaker behavior and automatic retries.

## Evaluation Results

| Evaluation Metric | Result |
|---|---:|
| Sales report claim extraction coverage | 100% (10/10) |
| Sales report correct outcomes | 80% (8/10) |
| Classification component tests | 100% (4/4) |
| Regression component tests | 100% (4/4) |
| End-to-end classification verification | 0% (0/4) |
| Causal claim flagging | 100% (1/1) |
| Average sales report LLM latency | 48.97 seconds |
| Average tokens per sales report | 1,382 |
| Local model API charges | $0 |

The introduction of partial failure handling allowed the system to recover eight usable outcomes from a report that previously failed entirely due to schema validation errors.

These results were obtained using small synthetic datasets and do not represent general model performance.

## Design Decisions

The system separates language understanding from numerical calculations. The LLM is responsible for extracting claims, while deterministic Python functions perform the actual calculations.

A rule-based orchestrator was selected instead of a multi-agent architecture to reduce computational overhead and improve predictability, reliability and testability.

A local LLM was selected to avoid external API charges and reduce dependency on cloud-based AI services.

## Limitations

- The small local LLM struggled to extract complete percentage change and classification claims.
- The system cannot establish causation from correlation alone.
- Prompt injection guardrails use basic pattern matching and are not comprehensive.
- The circuit breaker maintains its state in memory.
- Local model latency depends on available computational resources.
- Budget management limits report length, output tokens and retry attempts rather than tracking cumulative spending.
- Evaluation was conducted on small synthetic datasets.
- The system is a production-oriented prototype, not a fully deployed enterprise application.

## Future Improvements

- Improve structured claim extraction.
- Evaluate larger and more capable language models.
- Test using larger real-world datasets.
- Develop an interactive user interface.
- Introduce persistent monitoring and budget tracking.
- Expand supported analytical operations.

## Academic Context

This project was developed as part of the Generative AI and Large Language Models course in the Master of Science in Data Science program at Seattle University.

**Project Option:** Build a Harness