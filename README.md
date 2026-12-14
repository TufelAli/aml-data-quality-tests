# AML Data Quality & Rule Testing

Synthetic transaction dataset and Pytest suite for demonstrating AML-oriented test design and data validation.

## Run
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pytest -v
```

## Coverage
- Required-column/schema validation
- Illustrative structuring pattern
- Illustrative rapid-movement pattern
- Negative and missing-field cases

## Important limitations
The rules are intentionally simplified educational examples. They do not implement real regulatory thresholds, sanctions screening, customer risk scoring, account-level fund-flow tracing, alert disposition, or production AML decisioning. Thresholds are configurable test parameters, not claims about legal reporting limits. Use synthetic data only.
