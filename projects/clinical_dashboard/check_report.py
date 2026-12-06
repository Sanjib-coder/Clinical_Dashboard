"""Checks for build_report."""

from clinic_report import build_report
from clinic_tracker import load, VALID_CATEGORIES


def run_check(name, expected, got):
    """Print one readable expected/got/PASS or FAIL result."""
    verdict = "PASS" if expected == got else "FAIL"
    print("  {:<45} expected {:<30} got {:<30} {}".format(
        name, str(expected), str(got), verdict))
    return verdict == "PASS"


print("")
print("CHECKS FOR build_report")
print("")

results = []
sample_report = build_report(load("appointments_sample.csv"))
expected_sample_lines = [
    "Consultation | 2 | 240.00 | 13.7%",
    "Diagnostics | 2 | 550.50 | 31.4%",
    "Procedure | 1 | 890.00 | 50.7%",
    "Follow-up | 1 | 60.00 | 3.4%",
    "Pharmacy | 1 | 15.25 | 0.9%",
    "Grand visits: 7",
    "Grand spend: 1755.75",
    "Largest cost driver: Procedure",
]
sample_lines_found = all(line in sample_report for line in expected_sample_lines)
results.append(run_check(
    "sample report has expected totals and shares",
    True,
    sample_lines_found))

empty_report = build_report([])
expected_empty_lines = [
    "{} | 0 | 0.00 | 0.0%".format(category)
    for category in VALID_CATEGORIES
]
empty_lines_found = all(line in empty_report for line in expected_empty_lines)
empty_lines_found = empty_lines_found and "Grand visits: 0" in empty_report
empty_lines_found = empty_lines_found and "Grand spend: 0.00" in empty_report
results.append(run_check(
    "empty report shows zero without division by zero",
    True,
    empty_lines_found))

print("")
print("  {} of {} checks passed.".format(sum(results), len(results)))
print("")
