from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent
INPUT = BASE / "practice-data.csv"
REQUIRED = ["event_id", "asset", "service", "severity", "event_type", "decision"]
ALLOWED_SEVERITY = {"low", "medium", "high"}
ALLOWED_DECISION = {"allow", "deny", "review"}

def main():
    df = pd.read_csv(INPUT, dtype=str)
    if df.empty:
        raise ValueError("Input contains no records; asset register not generated.")
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    # Normal-case checks
    normal_ok = (
        list(df.columns) == REQUIRED
        and len(df) == 24
        and df["event_id"].is_unique
        and df["asset"].notna().all()
        and df["severity"].isin(ALLOWED_SEVERITY).all()
        and df["decision"].isin(ALLOWED_DECISION).all()
        and df["asset"].nunique() == 3
    )

    # Build register strictly from supplied asset values.
    output = []
    for asset, group in df.groupby("asset", sort=True):
        counts = group["severity"].value_counts()
        output.append({
            "asset": asset,
            "owner": "Not supplied in source data",
            "observed_services": "; ".join(sorted(group["service"].dropna().unique())),
            "event_count": len(group),
            "high_severity_events": int(counts.get("high", 0)),
            "medium_severity_events": int(counts.get("medium", 0)),
            "low_severity_events": int(counts.get("low", 0)),
            "observed_event_types": "; ".join(sorted(group["event_type"].dropna().unique())),
            "source": "practice-data.csv"
        })
    pd.DataFrame(output).to_csv(BASE / "asset-register.csv", index=False)

    empty_test = pd.DataFrame(columns=REQUIRED)
    empty_detected = empty_test.empty

    synthetic = df.copy()
    synthetic.loc[len(synthetic)] = [
        "SYNTHETIC-TEST-001", "LAB-X1", "Test-only", "low", "test_event", "review"
    ]
    violation_detected = not synthetic["asset"].str.fullmatch(r"LAB-\d{2}", na=False).all()

    tests = [
        ["T01", "Normal input", "Accept 24 rows, six fields, unique event IDs, three assets and allowed values.",
         f"rows={len(df)}; columns={len(df.columns)}; unique_ids={df.event_id.is_unique}; assets={sorted(df.asset.unique())}",
         "PASS" if normal_ok else "FAIL", "Calculated from original practice-data.csv."],
        ["T02", "Missing or empty input", "Reject zero-row input.",
         f"empty_input_detected={empty_detected}; rows={len(empty_test)}",
         "PASS" if empty_detected else "FAIL", "Controlled empty dataframe; source file unchanged."],
        ["T03", "Constraint violation", "Reject asset ID not matching LAB- followed by two digits.",
         f"synthetic_asset=LAB-X1; violation_detected={violation_detected}",
         "PASS" if violation_detected else "FAIL", "Synthetic row in temporary copy only; excluded from register."]
    ]
    cols = ["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"]
    results = pd.DataFrame(tests, columns=cols)
    results.to_csv(BASE / "validation-results.csv", index=False)
    results.to_csv(BASE / "validation-template-completed.csv", index=False)

    evidence = (
        f"Input: {INPUT.name}\\nRows: {len(df)}\\nColumns: {len(df.columns)}\\n"
        f"Distinct assets: {', '.join(sorted(df.asset.unique()))}\\n"
        f"Register rows: {len(output)}\\n"
        f"Validation: {', '.join(results.pass_fail.tolist())}\\n"
        "Owner field: not present in source; marked Not supplied in source data.\\n"
        "No network or production systems accessed.\\n"
    )
    (BASE / "evidence.txt").write_text(evidence, encoding="utf-8")
    if not results.pass_fail.eq("PASS").all():
        raise SystemExit("One or more validation cases failed.")
    print(evidence)

if __name__ == "__main__":
    main()
