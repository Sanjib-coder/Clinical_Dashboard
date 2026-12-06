"""Checks for add_appointment."""

from contextlib import redirect_stdout
from io import StringIO

from clinic_tracker import add_appointment


def run_check(name, expected, got):
    """Print one readable expected/got/PASS or FAIL result."""
    verdict = "PASS" if expected == got else "FAIL"
    print("  {:<45} expected {:<24} got {:<24} {}".format(
        name, expected, got, verdict))
    return verdict == "PASS"


print("")
print("CHECKS FOR add_appointment")
print("")

results = []

# A good entry should add exactly one appointment.
appointments = []
add_appointment(appointments, "PT-001", "2026-08-03", "Consultation", 120.00)
results.append(run_check(
    "a good entry increases length from 0 to 1",
    "length 1",
    "length {}".format(len(appointments))))

# A free appointment is valid and should still be stored.
appointments = []
add_appointment(appointments, "PT-001", "2026-08-03", "Consultation", 0)
got = "cost {}".format(appointments[0]["cost"]) if appointments else "not added"
results.append(run_check(
    "a zero-cost entry is added",
    "cost 0.0",
    got))

# A refused entry should preserve the list and print the reason.
appointments = [{
    "patient_ref": "PT-001",
    "date": "2026-08-03",
    "category": "Consultation",
    "cost": 120.0,
}]
before = list(appointments)
output = StringIO()
with redirect_stdout(output):
    add_appointment(appointments, "PT-002", "2026-08-03", "Consultation", -50)
reason_printed = "Cost cannot be negative." in output.getvalue()
got = "unchanged + reason printed" if appointments == before and reason_printed else "changed or no reason"
results.append(run_check(
    "a minus-50 entry is refused visibly",
    "unchanged + reason printed",
    got))

print("")
print("  {} of {} checks passed.".format(sum(results), len(results)))
print("")
