"""Checks for save and load."""

import csv
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

from clinic_tracker import load, save


def run_check(name, expected, got):
    """Print one readable expected/got/PASS or FAIL result."""
    verdict = "PASS" if expected == got else "FAIL"
    print("  {:<45} expected {:<30} got {:<30} {}".format(
        name, str(expected), str(got), verdict))
    return verdict == "PASS"


print("")
print("CHECKS FOR save and load")
print("")

results = []
temporary_path = Path(__file__).parent
saved_path = temporary_path / ".check_storage_round_trip.csv"
invalid_path = temporary_path / ".check_storage_invalid.csv"
try:
    missing_path = temporary_path / "missing.csv"
    results.append(run_check(
        "a missing file returns an empty list",
        [],
        load(missing_path)))

    sample_path = Path("appointments_sample.csv")
    with sample_path.open(newline="", encoding="utf-8") as handle:
        sample_records = [
            {
                "patient_ref": row["patient_ref"],
                "date": row["date"],
                "category": row["category"],
                "cost": float(row["cost"]),
            }
            for row in csv.DictReader(handle)
        ]

    save(sample_records, saved_path)
    results.append(run_check(
        "saved records reopen identically",
        sample_records,
        load(saved_path)))

    with invalid_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["patient_ref", "date", "category", "cost"],
        )
        writer.writeheader()
        writer.writerow({
            "patient_ref": "PT-BAD",
            "date": "2026-08-03",
            "category": "Consultation",
            "cost": "-50",
        })

    output = StringIO()
    with redirect_stdout(output):
        invalid_records = load(invalid_path)
    refused = invalid_records == [] and "Cost cannot be negative." in output.getvalue()
    results.append(run_check(
        "a negative-cost row is refused visibly",
        True,
        refused))
finally:
    saved_path.unlink(missing_ok=True)
    invalid_path.unlink(missing_ok=True)

print("")
print("  {} of {} checks passed.".format(sum(results), len(results)))
print("")
