"""Checks for total_by_category."""

import csv

from clinic_tracker import VALID_CATEGORIES, total_by_category


def run_check(name, expected, got):
    """Print one readable expected/got/PASS or FAIL result."""
    verdict = "PASS" if expected == got else "FAIL"
    print("  {:<45} expected {:<30} got {:<30} {}".format(
        name, str(expected), str(got), verdict))
    return verdict == "PASS"


print("")
print("CHECKS FOR total_by_category")
print("")

with open("appointments_sample.csv", newline="", encoding="utf-8") as handle:
    appointments = [
        {
            "patient_ref": row["patient_ref"],
            "date": row["date"],
            "category": row["category"],
            "cost": float(row["cost"]),
        }
        for row in csv.DictReader(handle)
    ]

results = []
totals = total_by_category(appointments)
results.append(run_check(
    "repeated Consultation visits are included",
    240.0,
    totals["Consultation"]))

empty_totals = total_by_category([])
expected_empty = {category: 0.0 for category in VALID_CATEGORIES}
results.append(run_check(
    "an empty list gives zero for every category",
    expected_empty,
    empty_totals))

print("")
print("  {} of {} checks passed.".format(sum(results), len(results)))
print("")
