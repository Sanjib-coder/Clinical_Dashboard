# Test results

This log records the scenarios that have been run. Each result shows the expected behavior,
the observed behavior, and whether the check passed.

## `check_entry`

Command used:

```text
python check_entry_checks.py
```

| # | Question / scenario | Expected | Actual | Result |
|---|---|---|---|---|
| 1 | Is a good appointment accepted? | Accepted | Accepted | PASS |
| 2 | Is a cost of exactly `0` accepted? | Accepted | Accepted | PASS |
| 3 | Is a cost of `-0.01` refused? | Refused | Refused | PASS |
| 4 | Is a cost of `-50` refused? | Refused | Refused | PASS |
| 5 | Is category `Astrology` refused? | Refused | Refused | PASS |

**Supplied check result: 5 of 5 passed.**

## Hypothetical total-function comparison

These are reasoning scenarios, not executed code tests:

| Version | Behavior | Consultation result | Assessment |
|---|---|---:|---|
| A | Stops after the first matching appointment; `PT-002` is skipped. | 120.00 | Incorrect |
| B | Adds every matching appointment before returning the total. | 240.00 | Correct approach |

Version B is the expected behavior because both Consultation appointments must be included.

### Detailed case record: Consultation total

| Field | Value |
|---|---|
| Input row 1 | `PT-001`, `2026-08-03`, Consultation, `120.00` |
| Input row 2 | `PT-002`, `2026-08-12`, Consultation, `120.00` |
| Independently expected amount | `240.00` |
| Version A actual amount | `120.00` — too low; it skipped the second matching row |
| Version B actual amount | `240.00` — correct; it included both matching rows |
| Result | Version B agrees with the independently calculated expectation |

### Mutation test: zero-cost comparison

| Field | Value |
|---|---|
| Temporary change | Changed `cost_value < 0` to `cost_value <= 0` |
| Expected effect | A valid free appointment would be refused |
| Check result | 4 of 5 passed; the exact-zero case failed (`expected accepted`, `got refused`) |
| Conclusion | The checks caught the boundary bug |
| Final code state | Restored the correct `cost_value < 0` comparison |

## Additional checks

These checks were run separately to verify numeric-text conversion and invalid input handling:

| # | Question / scenario | Expected | Actual | Result |
|---|---|---|---|---|
| 6 | Is numeric text `"120.00"` accepted? | Accepted | Accepted | PASS |
| 7 | Is numeric text `"0"` accepted? | Accepted | Accepted | PASS |
| 8 | Is numeric text `"-0.01"` refused? | Refused | Refused | PASS |
| 9 | Are missing reference/date, unknown category, and nonnumeric cost reported as problems? | Refused | Refused | PASS |

## Not tested yet

The results above show only that `check_entry` agrees with these cases. They do not prove that
the complete clinic tracker meets every requirement in `project_notes.md`.

## `add_appointment`

| # | Question / scenario | Expected | Actual | Result |
|---|---|---|---|---|
| 10 | Does a valid appointment append a dictionary with the four required fields and numeric cost? | Appended with cost `120.0` | Appended correctly | PASS |
| 11 | Does a negative-cost appointment print the problem and leave the existing list unchanged? | Refused; list unchanged | Refused; list unchanged | PASS |

The existing `check_entry` checks also passed after adding this function: **5 of 5 passed**.

### `check_add_appointment.py` run

| # | Question / scenario | Expected | Actual | Result |
|---|---|---|---|---|
| 12 | Does a good entry increase the list length from 0 to 1? | Length 1 | Length 1 | PASS |
| 13 | Is a zero-cost entry added? | Cost `0.0` stored | Cost `0.0` stored | PASS |
| 14 | Does a minus-50 entry leave the list unchanged and print a reason? | Unchanged + reason printed | Unchanged + reason printed | PASS |

**`check_add_appointment.py` result: 3 of 3 passed.**

## `total_by_category`

| # | Question / scenario | Expected | Actual | Result |
|---|---|---|---|---|
| 15 | Does the sample data include both Consultation visits? | Consultation total `240.00` | `240.00` | PASS |
| 16 | Does an empty list return zero for every valid category? | All five categories at `0.0` | All five categories at `0.0` | PASS |

**`check_totals.py` result: 2 of 2 passed.**

## `save` and `load`

| # | Question / scenario | Expected | Actual | Result |
|---|---|---|---|---|
| 17 | Does a missing file return an empty list? | `[]` | `[]` | PASS |
| 18 | Do saved sample records reopen identically? | Same seven records | Same seven records | PASS |
| 19 | Is a negative-cost row refused visibly? | Row refused with reason | Row refused with reason | PASS |

**`check_storage.py` result: 3 of 3 passed.**

## `build_report`

| # | Question / scenario | Expected | Actual | Result |
|---|---|---|---|---|
| 20 | Does the sample report show visits, spend, shares, grand totals, and largest cost driver? | All expected lines present | All expected lines present | PASS |
| 21 | Does an empty report show zero categories and avoid division by zero? | All categories zero; no error | All categories zero; no error | PASS |

**`check_report.py` result: 2 of 2 passed.**

## Invalid-row import test

| # | Question / scenario | Expected | Actual | Result |
|---|---|---|---|---|
| 22 | Does a temporary negative-cost row get refused without changing the report total? | Row refused; 7 visits and 1755.75 remain | Row refused; 7 visits and 1755.75 remained | PASS |
| 23 | After removing the temporary row, does the original report return? | Original totals restored | 7 visits and 1755.75 restored | PASS |

The synthetic row was removed from `appointments_sample.csv` after the test.

The first run exposed a formatting error in the check file when printing dictionaries; the
check file was corrected to format expected and actual values as text, then all checks passed.
