# Your session pack

**Applications of AI and Agentic AI in Healthcare, Week 2 Mentor-Led Session**
AI-Assisted Coding with Codex in VS Code

**Rule zero: synthetic data only. Never real patient information, at any point.**
Not in a prompt, not in a file, not in a screenshot.

---

## Before the session

1. Make a clean, empty folder on your computer. Open it as your VS Code workspace.
2. Copy the files from this pack into it.
3. That is all. You do not need to install or read anything else.

You will not be writing code from memory. You will be asking for it, reading it back, and
deciding whether it is safe to use.

---

## What is in here

| File | What it is |
|---|---|
| `project_notes.md` | The decisions. Plain English, nothing runs. This is what we point the AI back to when it drifts. Read it before the session. |
| `appointments_sample.csv` | Seven made-up appointment rows. No real patient data anywhere. |
| `check_entry_checks.py` | Five checks that prove one piece behaves. You will run this in Step 6. |
| `catch_up_release_at_the_break/` | Do not open this until your mentor says so. |

There are no finished `.py` files in this pack on purpose. Handing over the answers before you
build undercuts the whole point. You will get them after the session.

---

## The two file types, and why the difference matters

> The `.md` files hold the decisions. The `.py` files hold the work.

`project_notes.md` is plain text. It runs nothing and breaks nothing. That is exactly why it is
the right place for requirements: you can read it, edit it, and argue with it without touching
anything that executes.

`clinic_tracker.py` is the thing the computer actually runs.

A decision that only lives in the chat window is a decision the AI will forget.

---

## Write this down before the session starts

From `appointments_sample.csv`, Consultation is two visits at 120.00 each.

**You should see 240.00.**

Write that number on paper. Knowing the answer before you ask is the single most useful habit
in this session, and you will use this number three separate times.

---

## After the session

You will be sent a second folder containing the finished code, the report step, and the checks.
Slide 33 of the deck tells you what to do with it. The short version: rebuild one piece on your
own, and confirm the report prints 1,755.75 across seven appointments.

## Do not open until your mentor says so

This folder exists so that nobody is left behind in the second half of the session.

`clinic_tracker_starter.py` contains:

- **`check_entry`, finished.** This is the piece built together in the first half. If your own
  version worked, you do not need this. If you fell behind, this puts you back on the same
  footing as everyone else.
- **`add_appointment`, named but not built.** This one is yours. That is the exercise.

Opening this early means watching the first half instead of doing it, which is the one thing
that will stop the session working for you.

## Version 1 build plan

### What version 1 does

- Add an appointment with a patient reference, date, category, and cost.
- Calculate spending by category.
- Save appointments and reopen them later.
- Produce a manager-readable report with visits, spend, share, and largest cost driver.

### What version 1 leaves out

- No interface.
- No email or notifications.
- No database.
- No real patient data. Synthetic data only.

### Build order

Use the eight-step process for each pass: define the goal, ask for a plan, convert it to one
small task, implement only that task, add validation hooks and tests, debug and review, then
refactor without changing behaviour before starting the next pass.

1. **`check_entry`**
   - Require a patient reference and date.
   - Accept only valid categories.
   - Accept zero cost.
   - Refuse negative or nonnumeric costs.
2. **`add_appointment`**
   - Add one validated appointment to the list.
   - Refuse invalid entries without adding them.
3. **`total_by_category`**
   - Return totals for every valid category, including zero-activity categories.
   - Handle an empty appointment list.
4. **`save` and `load`**
   - Save the appointment list to a file and reopen it with the same data.
   - Report malformed saved data clearly.
5. **`build_report`**
   - Show visits, spend, and percentage share per category.
   - Show total visits, total spend, and the largest cost driver.
   - Avoid division errors when spending is zero.

## Implementation details

For a new-joiner walkthrough, see [`ONBOARDING.md`](ONBOARDING.md).

The working files are:

| File | Purpose |
|---|---|
| `clinic_tracker.py` | Validates entries, adds appointments, totals spending, and saves or loads CSV records. |
| `clinic_report.py` | Builds and prints the manager-facing spending summary. |
| `appointments_sample.csv` | Seven synthetic appointment records used as the reference data. |
| `project_notes.md` | The behavior decisions and expected totals. |
| `test_results.md` | The expected, actual, and PASS/FAIL record for each scenario. |

## Running the tool

From this folder, run the report with:

```text
python clinic_report.py
```

The sample data should produce 7 visits and total spending of **1755.75**. Procedure is the
largest cost driver at **890.00**.

## Running the checks

Run the checks directly with Python:

```text
python check_entry_checks.py
python check_add_appointment.py
python check_totals.py
python check_storage.py
python check_report.py
```

The checks cover valid entries, zero and negative costs, unknown categories, repeated visits,
empty totals, CSV round trips, invalid imported rows, report shares, and zero-total reports.

## Data and safety

All records in this project are synthetic. Never place real patient information or protected
health information in this folder. Version 1 deliberately has no interface, database, email,
or notification system.
