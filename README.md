# SWYNEX — Inventory Lab Assets

## Project
Security Analyst Internship — Task 01: Inventory lab assets.

This is a simulated authorized practice-lab exercise using fictional data supplied with the task. No real accounts, production systems, or customer/student records were accessed.

## Deliverables
- `asset_register.csv` — main output; one row per distinct supplied asset.
- `input_practice-data.csv` — preserved original practice input.
- `input_data-dictionary.csv` — preserved field definitions.
- `input_validation-template.csv` — original blank validation template.
- `completed_validation_template.csv` and `validation_results.csv` — completed test records.
- `evidence/validation_log.txt` — observed validation results.
- `README.md` — workflow, assumptions, and limitations.
- `validate_inventory.py` — reproducible local validation and register-generation script.

## Tools
Python 3 and pandas. The CSV files can also be opened in spreadsheet software.

## Workflow
1. Preserve the supplied CSV inputs without editing them.
2. Read the data dictionary and confirm the six source fields: `event_id`, `asset`, `service`, `severity`, `event_type`, and `decision`.
3. Validate required columns, blank values, allowed categorical values, and duplicate event IDs.
4. Group source records by the supplied `asset` identifier.
5. Generate `asset_register.csv`, summarizing observed services, event count, severity values, event types, and decisions for each asset.
6. Run the three validation cases and record expected and observed results in the validation files and evidence log.

## Assumptions and decisions
- The `asset` field is treated as the supplied fictional asset identifier.
- Each distinct asset identifier is represented once in the asset register.
- `event_record_count` is the number of source event rows associated with that asset; it is not a claim about the number of physical devices.
- Observed values are listed as supplied; no event is reclassified and no source row is silently removed.
- The data dictionary describes `event_id` as a synthetic identifier to preserve as text.
- Owner information is not present in the supplied six-field practice dataset or its data dictionary. The register therefore uses `Not provided in source data`; no owner is guessed or invented.
- Allowed values used for validation are the values documented/observed in the supplied practice data: severity `low`, `medium`, `high`; decision `allow`, `deny`, `review`; event type `access_denied`, `configuration_change`, `login`; service `Consultation`, `Installation`, `Repair`.

## Validation
- T01 normal input: expects 24 records and 3 distinct assets.
- T02 empty input: expects rejection.
- T03 constraint violation: expects rejection of unsupported severity `urgent`.
See `validation_results.csv` and `evidence/validation_log.txt`.

## Limitations
- The supplied data is event-oriented, not a complete hardware/software inventory.
- No owner names, asset descriptions, IP addresses, hostnames, locations, serial numbers, or purchase details were supplied.
- Event records do not prove that an asset is currently active, secure, or vulnerable.
- The output is limited to the supplied fictional practice data and should not be represented as a real client audit.

## Reproduce
From this folder, install pandas if needed (`python -m pip install pandas`) and run:

```bash
python validate_inventory.py
```

The script regenerates `asset_register.csv` from the preserved input file. The validation results and evidence log are the recorded results from the three test cases described above.
