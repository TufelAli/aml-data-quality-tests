from __future__ import annotations
import pandas as pd

REQUIRED_COLUMNS = {"transaction_id", "customer_id", "amount", "currency", "country", "timestamp"}

def validate_schema(df: pd.DataFrame) -> list[str]:
    missing = sorted(REQUIRED_COLUMNS - set(df.columns))
    return [f"Missing required column: {name}" for name in missing]

def flag_structuring(df: pd.DataFrame, threshold: float = 10000.0,
                     window_count: int = 3) -> set[str]:
    """Illustrative rule: flag customers with >= window_count transactions
    individually below threshold whose combined amount reaches threshold.
    This is a test example, not a production AML rule or legal threshold.
    """
    if not REQUIRED_COLUMNS.issubset(df.columns):
        raise ValueError("Input does not contain the required transaction columns")
    work = df.copy()
    work["amount"] = pd.to_numeric(work["amount"], errors="coerce")
    work = work.dropna(subset=["amount", "customer_id"])
    flagged = set()
    for customer_id, group in work.groupby("customer_id"):
        candidates = group[group["amount"] < threshold]
        if len(candidates) >= window_count and candidates["amount"].sum() >= threshold:
            flagged.add(str(customer_id))
    return flagged

def flag_rapid_movement(df: pd.DataFrame, minimum_outflow: float = 5000.0) -> set[str]:
    """Illustrative synthetic-data rule: identify customer IDs with both
    inbound and outbound activity and total outbound >= minimum_outflow.
    Real implementations need account-level direction and time-window logic.
    """
    if "direction" not in df.columns:
        raise ValueError("direction column is required")
    work = df.copy()
    work["amount"] = pd.to_numeric(work["amount"], errors="coerce")
    flagged = set()
    for customer_id, group in work.groupby("customer_id"):
        directions = set(group["direction"].str.lower())
        outflow = group.loc[group["direction"].str.lower() == "out", "amount"].sum()
        if {"in", "out"}.issubset(directions) and outflow >= minimum_outflow:
            flagged.add(str(customer_id))
    return flagged
