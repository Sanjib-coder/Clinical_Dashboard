# Clinical Dashboard Project Instructions

These instructions apply only to `projects/clinical_dashboard/`. The workspace-level
`AGENTS.md` supplies general safety, workflow, and Git rules.

## Source of truth

Read `project_notes.md` before changing code. It defines the behavior decisions for this
synthetic clinic appointment tracker.

## Scope

Version 1 validates and adds appointments, totals spending by category, saves and reopens CSV
records, and prints a manager-readable report. It excludes interfaces, databases, email,
notifications, and real patient data.

Valid categories are Consultation, Diagnostics, Procedure, Follow-up, and Pharmacy.

Important rules:

- Zero cost is allowed.
- Negative costs are refused.
- Missing patient references or dates are refused.
- Unknown categories are refused.
- Empty lists must not crash.
- Reports include categories with no activity.
- The sample expectation is 7 visits and total spending of `1755.75`.

## Build order

1. `check_entry`
2. `add_appointment`
3. `total_by_category`
4. `save` and `load`
5. `build_report`

## Checks

Run the relevant scripts directly with `python` from this directory. Keep each scenario in its
appropriate `check_*.py` file and record expected, actual, and PASS/FAIL results in
`test_results.md`.
