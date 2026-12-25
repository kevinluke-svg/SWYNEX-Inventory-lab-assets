import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "input_practice-data.csv"
REQUIRED = ["event_id", "asset", "service", "severity", "event_type", "decision"]
ALLOWED = {
    "severity": {"low", "medium", "high"},
    "decision": {"allow", "deny", "review"},
    "event_type": {"access_denied", "configuration_change", "login"},
    "service": {"Consultation", "Installation", "Repair"},
}

def validate(data):
    if data is None or len(data) == 0:
        return False, "Rejected: input is empty or missing."
    missing = [c for c in REQUIRED if c not in data.columns]
    if missing:
        return False, "Rejected: missing required columns: " + ", ".join(missing)
    if data[REQUIRED].isna().any().any() or (data[REQUIRED] == "").any().any():
        return False, "Rejected: blank required field found."
    for field, allowed in ALLOWED.items():
        invalid = sorted(set(data[field]) - allowed)
        if invalid:
            return False, f"Rejected: unsupported {field} value(s): {', '.join(invalid)}."
    if data["event_id"].duplicated().any():
        return False, "Rejected: duplicate event_id found."
    return True, f"Accepted: {len(data)} records; {data['asset'].nunique()} distinct assets."

def main():
    data = pd.read_csv(INPUT, dtype=str).fillna("")
    ok, message = validate(data)
    if not ok:
        raise SystemExit(message)

    rows = []
    for asset, group in data.groupby("asset", sort=True):
        rows.append({
            "asset_id": asset,
            "owner": "Not provided in source data",
            "services_observed": "; ".join(sorted(group["service"].unique())),
            "event_record_count": len(group),
            "severity_values_observed": "; ".join(sorted(group["severity"].unique())),
            "event_types_observed": "; ".join(sorted(group["event_type"].unique())),
            "decisions_observed": "; ".join(sorted(group["decision"].unique())),
            "source": "input_practice-data.csv",
            "data_status": "Fictional practice data",
        })
    pd.DataFrame(rows).to_csv(ROOT / "asset_register.csv", index=False)
    print(message)
    print("Wrote asset_register.csv")

if __name__ == "__main__":
    main()
