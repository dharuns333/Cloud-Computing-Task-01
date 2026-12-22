"""Validate the supplied practice dataset for Task 1.
Run: python validate_task1.py
Requires: pandas
"""
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
INPUT = HERE / "original_practice_data.csv"
OUTPUT = HERE / "working_output.csv"
RESULTS = HERE / "validation-results.csv"

REQUIRED = ["component", "environment", "requests", "storage_gb", "unit_cost"]
ALLOWED_COMPONENTS = {"compute", "storage", "network"}
ALLOWED_ENVIRONMENTS = {"local", "preview"}

def validate(df):
    errors = []
    if df is None or df.empty:
        return False, ["Input is empty or missing"]
    if list(df.columns) != REQUIRED:
        errors.append("Required columns/schema do not match")
        return False, errors
    if df[REQUIRED].isnull().any().any():
        errors.append("Missing values found")
    if not df["component"].isin(ALLOWED_COMPONENTS).all():
        errors.append("component must be compute, storage, or network")
    if not df["environment"].isin(ALLOWED_ENVIRONMENTS).all():
        errors.append("environment must be local or preview")
    for field in ["requests", "storage_gb", "unit_cost"]:
        values = pd.to_numeric(df[field], errors="coerce")
        if values.isna().any():
            errors.append(f"{field} must be numeric")
        elif (values < 0).any():
            errors.append(f"{field} must be non-negative")
    requests = pd.to_numeric(df["requests"], errors="coerce")
    if requests.notna().all() and (requests % 1 != 0).any():
        errors.append("requests must be a whole number")
    return len(errors) == 0, errors

def main():
    source = pd.read_csv(INPUT)
    ok, errors = validate(source)
    if not ok:
        raise SystemExit("Normal input failed: " + "; ".join(errors))
    source.to_csv(OUTPUT, index=False)

    empty = pd.DataFrame(columns=REQUIRED)
    empty_ok, empty_errors = validate(empty)

    negative = source.iloc[[0]].copy()
    negative.loc[negative.index[0], "requests"] = -1
    negative_ok, negative_errors = validate(negative)

    results = [
        ["T01", "Normal input", "Accept 24 records and preserve schema/values",
         f"Accepted {len(source)} records; {int(source.isnull().sum().sum())} missing values",
         "PASS" if ok else "FAIL", "working_output.csv"],
        ["T02", "Missing or empty input", "Reject empty input",
         "; ".join(empty_errors), "PASS" if not empty_ok else "FAIL", "validation log"],
        ["T03", "Constraint violation (requests=-1)", "Reject negative numeric values",
         "; ".join(negative_errors),
         "PASS" if not negative_ok and any("non-negative" in e for e in negative_errors) else "FAIL",
         "validation log"],
    ]
    pd.DataFrame(results, columns=[
        "test_id", "test_case", "expected", "observed", "pass_fail", "evidence"
    ]).to_csv(RESULTS, index=False)
    print(pd.read_csv(RESULTS).to_string(index=False))
    print("\nWorking output saved:", OUTPUT)

if __name__ == "__main__":
    main()
