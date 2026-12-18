# Simple Startup Pitch Deck 

An AI-powered document auditing application that extracts
key business and financial metrics from startup pitch decks,
verifies their source evidence, and detects potential
numerical inconsistencies.

The system combines LLM-based information extraction with
deterministic validation to reduce reliance on LLM reasoning
during numerical comparisons.

## Features

- Page-level PDF text extraction.
- LLM-powered business metric extraction.
- Structured output using Pydantic.
- Source evidence verification against original PDF content.
- Period and context normalization.
- Rule-based numerical consistency checking.
- REST API for PDF uploads and audit report generation.
- JSON output with page-level evidence.
- Manual review flags for incomplete or ambiguous information.

## Supported Metrics

| Category | Metrics |
|----------|---------|
| Financial | Revenue, ARR, MRR |
| User Acquisition | Users, Active Users, MAU, DAU |
| Customer Base | Registered Users, Paying Users |
| Fundraising | Funding Ask |

## System Architecture

```mermaid
flowchart TD
    A[Startup Pitch Deck PDF] --> B[PDF Loader]
    B --> C[LLM Metric Extractor]
    C --> D[Pydantic Structured Output]
    D --> E[Evidence Verification]
    E --> F[Context Normalization]
    F --> G[Deterministic Consistency Checker]
    G --> H[Audit Report]
    H --> I[FastAPI JSON Response]
```

## How It Works

### 1. PDF Loading

The application uses LangChain PyPDFLoader to extract
text from each PDF page while preserving page metadata.

### 2. Metric Extraction

A Hugging Face language model extracts business metrics
and their associated information, including:

- Metric category
- Numerical value
- Currency
- Reporting period
- Actual or projected status
- Source page
- Original textual evidence

The extracted information is converted into structured
Pydantic objects.

### 3. Evidence Verification

The system compares the extracted evidence with the
original PDF text to determine whether the quoted source
exists in the document.

Metrics with unverified evidence are marked for further
review when relevant to a potential inconsistency.

### 4. Context Normalization

Extracted periods are normalized where supported to
improve consistency across different document formats.

For example:

| Original Period | Normalized Period |
|-----------------|-------------------|
| March 2026 | 2026-03 |
| Mar 2026 | 2026-03 |
| FY2025 | FY2025 |

### 5. Consistency Validation

The consistency checker compares metrics using
deterministic Python rules.

Comparisons are based on:

- Metric category
- Numerical value
- Reporting period
- Currency
- Actual or projected status
- Evidence verification status

The system does not treat every numerical difference
as an inconsistency.

### 6. Audit Report Generation

The final report contains all extracted metrics,
source evidence, and detected inconsistencies.

## Validation Status

| Status | Description |
|--------|-------------|
| inconsistent | Different values under comparable contexts |
| needs_review | Missing context or unverified source evidence |
| No flag | No comparable numerical conflict detected |

The application flags potential inconsistencies for
human review rather than deciding which value is correct.

## Tech Stack

| Technology | Purpose |
|------------|---------|
| Python 3.11 | Core programming language |
| FastAPI | REST API development |
| LangChain | PDF loading and LLM orchestration |
| Hugging Face | Language model inference |
| PyPDF | PDF text extraction |
| Pydantic | Structured output and data validation |
| Decimal | Numerical precision |
| Regex | Text and period normalization |
| Uvicorn | ASGI web server |
| uv | Dependency and environment management |

## Project Structure

```text
Simple-Startup-Pitch-Deck/
├── src/
│   ├── api/
│   │   └── routes.py
│   ├── config/
│   │   └── llm.py
│   ├── loaders/
│   │   └── pdf_loader.py
│   ├── extractors/
│   │   └── metric_extractor.py
│   ├── normalizers/
│   │   └── period_normalizer.py
│   ├── validators/
│   │   ├── evidence_verifier.py
│   │   └── consistency_checker.py
│   ├── pipelines/
│   │   └── audit_pipeline.py
│   └── schemas/
│       ├── extraction.py
│       ├── validation.py
│       └── report.py
├── data/
│   ├── pitchdesk.pdf
│   └── Pitch_desk2.pdf
├── outputs/
│   └── sample_output.json
├── app.py
├── main.py
├── .env.example
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone <https://github.com/IttikornMafaka/Sample-StartUp-Pitch-Desk>
cd Sample-Startup-Pitch-Deck
```

### 2. Install dependencies

Make sure Python and uv are installed.

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file based on `.env.example`.

```env
HUGGINGFACEHUB_API_TOKEN=your_api_token
HF_MODEL_ID=Qwen/Qwen3-30B-A3B-Instruct-2507
```

The selected model must have an available Hugging Face
inference provider.

Never commit API tokens or the `.env` file to GitHub.

## Usage

### Run the Audit Pipeline

Set the PDF path in `main.py` and execute:

```bash
uv run python main.py
```

The generated report is saved to:

```text
outputs/sample_output.json
```

### Run the FastAPI Server

```bash
uv run uvicorn app:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /health | Check API health |
| POST | /audit | Upload and audit a PDF |

### Example Request

```bash
curl -X POST \
  http://127.0.0.1:8000/audit \
  -F "file=@data/pitchdesk.pdf"
```

For Windows PowerShell, use `curl.exe` instead of `curl`
if necessary.

## Sample Output

The following is a shortened example based on the
FieldNest sample evaluation.

```json
{
    "file_name": "Pitch_desk2.pdf",
    "total_pages": 6,
    "validation_report": {
        "total_metrics": 12,
        "inconsistencies": [
            {
                "metric": "revenue",
                "status": "inconsistent",
                "first_metric": {
                    "value": "840000",
                    "currency": "EUR",
                    "period": "Q1 2026",
                    "page": 3,
                    "evidence_verified": true
                },
                "second_metric": {
                    "value": "920000",
                    "currency": "EUR",
                    "period": "Q1 2026",
                    "page": 4,
                    "evidence_verified": true
                },
                "reason": "Different values under the same context."
            }
        ]
    }
}
```

The complete report includes all extracted metrics
and both detected inconsistencies.

## Manual Evaluation

The application was manually evaluated using fictional
startup pitch decks containing intentionally inconsistent
business and financial information.

### FieldNest Sample

| Metric | Expected Result | System Result |
|--------|----------------|---------------|
| Revenue: EUR 840K vs EUR 920K | Inconsistent | Inconsistent |
| MAU: 48,500 vs 52,000 | Inconsistent | Inconsistent |
| ARR: EUR 3.2M vs EUR 3,200,000 | No conflict | No conflict |
| Funding Ask: EUR 4.5M vs EUR 4,500,000 | No conflict | No conflict |
| March MAU vs April MAU | Different periods | No conflict |

### Evaluation Results

| Evaluation Metric | Result |
|-------------------|--------|
| Extracted Claims | 12/12 |
| Evidence Matches | 12/12 |
| Expected Inconsistencies | 2 |
| True Positives | 2 |
| False Positives | 0 |
| False Negatives | 0 |
| Conflict Detection Precision | 100% |
| Conflict Detection Recall | 100% |
| Conflict Detection F1-score | 100% |

These results represent a single controlled synthetic
document and should not be interpreted as general
performance across all startup pitch decks.

A minor extraction error was also observed where a
non-monetary user metric received a currency field.

## Design Decisions

The application uses a hybrid approach that separates
semantic information extraction from numerical validation.

LLMs provide flexibility in understanding different
document structures, while deterministic rules provide
more transparent numerical comparisons.

Evidence verification and period normalization introduce
additional safeguards against unreliable extraction and
incorrect comparisons.

This approach makes the application more explainable
and easier to maintain than relying entirely on LLM
reasoning.

## Limitations

- Supports text-based PDF documents.
- OCR for scanned documents is not currently implemented.
- Complex tables and charts may not be extracted correctly.
- LLM extraction may contain missing or incorrectly
  classified information.
- Textual evidence verification does not independently
  guarantee numerical extraction correctness.
- Period normalization supports a limited range of formats.
- Evaluation is currently limited to synthetic pitch decks.
- Authentication and production resource controls are
  not implemented.
- Extracted document text is sent to the configured
  Hugging Face inference provider.

## Future Improvements

- OCR and advanced document parsing.
- Numerical evidence verification.
- Expanded period and metric normalization.
- Evaluation using diverse real-world pitch decks.
- Automated unit and integration testing.
- Docker containerization.
- Cloud deployment.