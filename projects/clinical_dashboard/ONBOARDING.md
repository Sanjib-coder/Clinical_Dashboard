# Clinical Dashboard: New Joiner Guide

This guide explains what the clinical dashboard must do, where each requirement is implemented,
and how the work was developed and checked.

## Start here

Read the files in this order:

1. `project_notes.md` — the behavioral requirements and decisions.
2. `README.md` — project scope, commands, and safety rules.
3. `clinic_tracker.py` — validation, appointments, totals, and CSV storage.
4. `clinic_report.py` — the manager-facing summary.
5. `check_*.py` — executable checks for each pass.
6. `test_results.md` — expected results, actual results, and PASS/FAIL history.

## Version 1 scope

The tool tracks synthetic clinic appointment expenses. It can add appointments, total spending
by category, save and reopen records, and print a spending summary. It deliberately has no user
interface, database, email, notifications, or real patient data.

## Requirement-to-code map

| Requirement | Implementation | Evidence |
|---|---|---|
| Validate reference, date, category, and cost | `clinic_tracker.py:check_entry` | `check_entry_checks.py` |
| Add a valid appointment and refuse invalid input | `clinic_tracker.py:add_appointment` | `check_add_appointment.py` |
| Total every category, including repeated visits and zero categories | `clinic_tracker.py:total_by_category` | `check_totals.py` |
| Save and reopen four-field CSV records | `clinic_tracker.py:save` and `load` | `check_storage.py` |
| Print visits, spend, share, totals, and largest driver | `clinic_report.py:build_report` | `check_report.py` |

The reference CSV contains seven synthetic appointments. The independently expected total is
`1755.75`, with Consultation contributing `240.00` across two visits.

## Development process

Each function was handled as one pass through the eight-step loop:

```mermaid
flowchart LR
    Notes[Read project_notes.md] --> Goal[Define one small goal]
    Goal --> Plan[Plan before coding]
    Plan --> Implement[Implement one function]
    Implement --> Checks[Add and run checks]
    Checks --> Review[Compare expected vs actual]
    Review --> Refactor[Refactor without changing behavior]
    Refactor --> Next[Repeat for the next pass]
```

The build order is:

1. `check_entry`
2. `add_appointment`
3. `total_by_category`
4. `save` and `load`
5. `build_report`

## Runtime architecture

```mermaid
flowchart TD
    Input["appointments_sample.csv or new records"] --> Load["load()"]
    Load --> Validate["check_entry()"]
    Validate --> Add["add_appointment()"]
    Add --> Records["Appointment records"]
    Records --> Totals["total_by_category()"]
    Records --> Save["save()"]
    Records --> Report["build_report()"]
    Totals --> Report
    Report --> Summary["Visits, spend, share, largest cost driver"]
    Checks["check_*.py"] -. verifies .-> Validate
    Checks -. verifies .-> Add
    Checks -. verifies .-> Totals
    Checks -. verifies .-> Save
    Checks -. verifies .-> Report
```

## Important decisions

- Zero cost is valid: zero means free, not invalid.
- Negative cost is refused and must not change the appointment list.
- Missing reference or date is refused.
- Unknown categories are refused.
- Missing files load as an empty list.
- Reports include every valid category, even with zero visits.
- All data must remain synthetic.

## Verification

Run the checks directly from this folder:

```text
python check_entry_checks.py
python check_add_appointment.py
python check_totals.py
python check_storage.py
python check_report.py
```

Read every individual expected/actual line, not only the final count. If a result cannot be
independently verified, stop and escalate it before using the tool in a real workflow.
