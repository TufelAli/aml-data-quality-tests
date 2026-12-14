import pandas as pd
import pytest
from src.aml_rules import validate_schema, flag_structuring, flag_rapid_movement

def transactions():
    return pd.DataFrame([
        {"transaction_id":"T1","customer_id":"C100","amount":4000,"currency":"USD","country":"US","timestamp":"2026-01-01","direction":"in"},
        {"transaction_id":"T2","customer_id":"C100","amount":3500,"currency":"USD","country":"US","timestamp":"2026-01-02","direction":"out"},
        {"transaction_id":"T3","customer_id":"C100","amount":3000,"currency":"USD","country":"US","timestamp":"2026-01-03","direction":"out"},
        {"transaction_id":"T4","customer_id":"C200","amount":250,"currency":"USD","country":"GB","timestamp":"2026-01-03","direction":"in"}
    ])

def test_schema_is_valid():
    assert validate_schema(transactions()) == []

def test_schema_reports_missing_fields():
    errors = validate_schema(pd.DataFrame({"transaction_id": ["T1"]}))
    assert "Missing required column: customer_id" in errors

def test_structuring_rule_flags_customer_with_multiple_subthreshold_items():
    assert flag_structuring(transactions(), threshold=10000, window_count=3) == {"C100"}

def test_structuring_rule_does_not_flag_low_total():
    df = transactions().iloc[[3]]
    assert flag_structuring(df, threshold=10000, window_count=3) == set()

def test_rapid_movement_rule():
    assert flag_rapid_movement(transactions(), minimum_outflow=5000) == {"C100"}

def test_rapid_movement_requires_direction():
    df = transactions().drop(columns=["direction"])
    with pytest.raises(ValueError, match="direction"):
        flag_rapid_movement(df)
