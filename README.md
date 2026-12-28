# Task 01 – Inventory Lab Assets

## Purpose
This is a simulated authorized practice-lab audit. The output inventories only the fictional assets present in the supplied `practice-data.csv`. It is not a real client assessment.

## Deliverables
- `asset-register.csv` – one row per distinct supplied asset.
- `validation-results.csv` – three executed validation cases with expected result, observed result, pass/fail and evidence.
- `validation-template-completed.csv` – the supplied validation template populated with the same results.
- `audit_workflow.py` – reproducible Python/pandas workflow.
- `evidence.txt` – concise execution and validation summary.
- Original supplied inputs are retained in this package.

## Inputs and field meanings
`practice-data.csv` contains 24 records and these six fields:
- `event_id`: synthetic identifier; preserve as text.
- `asset`: fictional practice asset identifier.
- `service`: fictional service value observed in the event.
- `severity`: fictional severity value.
- `event_type`: fictional event type.
- `decision`: fictional decision value.

`data-dictionary.csv` is the authority for the supplied field descriptions. `validation-template.csv` is the provided validation template.

## Decisions and assumptions
1. The source contains event records, not a pre-existing asset inventory. The register is derived by grouping records by distinct `asset` value.
2. Only assets explicitly present in the supplied data are included: `LAB-01`, `LAB-02`, and `LAB-03`.
3. The source does not contain an owner field or owner mapping. The register therefore states `Not supplied in source data`; no owner is inferred or fabricated.
4. `service` and `event_type` are recorded as observed values across events for each asset. They are not treated as authoritative configuration or ownership attributes.
5. Event counts and severity counts are calculated from the 24 supplied rows. No missing values are silently replaced.
6. For validation, the allowed severity values observed and checked are `low`, `medium`, `high`; allowed decision values are `allow`, `deny`, `review`. Asset identifier format `LAB-` plus two digits is an explicit validation rule used for the negative test.
7. The invalid asset `LAB-X1` is a clearly labeled synthetic test value used only in a temporary validation copy. It is not included in the asset register or original input.

## Workflow
1. Read the original CSV inputs as text to preserve identifiers and labels.
2. Check required columns, row count, unique event IDs, asset count and enumerated values.
3. Group the supplied event records by asset.
4. Produce one register row per asset, with owner explicitly unresolved because the source does not provide it.
5. Run normal, empty-input and constraint-violation tests.
6. Save outputs separately; retain original input files unchanged.

## Validation summary
- T01 Normal input: PASS – 24 records, six fields, unique event IDs, three assets and valid severity/decision values.
- T02 Empty input: PASS – zero-row input is detected and rejected.
- T03 Constraint violation: PASS – synthetic `LAB-X1` fails the documented asset identifier pattern.

## Limitations
- Ownership cannot be established from the supplied fields. Obtain an approved owner-to-asset mapping from the fictional lab's data owner before treating ownership as verified.
- The data is event-oriented. It does not establish asset hostname, IP address, operating system, physical location, criticality, lifecycle state or network exposure.
- The observed services and event types are summaries of supplied event records, not proof that those services are currently installed or active.
- This is a static CSV analysis only; no scanning, account access, production access or network activity was performed.

## Reproduction
Requires Python 3 and pandas. Place `practice-data.csv` and `audit_workflow.py` in the same directory, then run:

```bash
python audit_workflow.py
```

The script writes `asset-register.csv`, `validation-results.csv`, `validation-template-completed.csv` and `evidence.txt` to the current directory. It does not modify the source CSV.
