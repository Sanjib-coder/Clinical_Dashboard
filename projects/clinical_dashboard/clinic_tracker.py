VALID_CATEGORIES = [
    "Consultation",
    "Diagnostics",
    "Procedure",
    "Follow-up",
    "Pharmacy",
]


def check_entry(patient_ref, date, category, cost):
    # Validate one appointment before it is added.
    # Start with no reported problems.
    problems = []

    # ASSUMPTION: An empty or false-like reference counts as missing.
    # Check whether the required patient reference was supplied.
    if not patient_ref:
        # Record the missing-reference problem for the caller.
        problems.append("Patient reference is missing.")

    # ASSUMPTION: An empty or false-like date counts as missing.
    # Check whether the required appointment date was supplied.
    if not date:
        # Record the missing-date problem for the caller.
        problems.append("Date is missing.")

    # Check whether the category is one of the allowed categories.
    if category not in VALID_CATEGORIES:
        # Record the unknown-category problem for the caller.
        problems.append(f"Unknown category: {category}")

    # ASSUMPTION: Numeric text such as "120.00" should be accepted as a cost.
    # Try to convert the supplied cost into a number for comparison.
    try:
        # Store the converted cost for the validation below.
        cost_value = float(cost)
    # ASSUMPTION: A nonnumeric cost should become a problem instead of raising.
    # Handle values that cannot be converted to a number.
    except (TypeError, ValueError):
        # Record the invalid-cost problem for the caller.
        problems.append("Cost is not a number.")
        # Return the problems because the cost cannot be checked further.
        return problems

    # Negative costs are refused; zero is allowed.
    # Compare explicitly so that zero remains valid.
    if cost_value < 0:
        # Record the negative-cost problem for the caller.
        problems.append("Cost cannot be negative.")

    # Return all problems; an empty list means the entry was accepted.
    return problems


def add_appointment(appointments, patient_ref, date, category, cost):
    # Add one validated appointment to the list.
    problems = check_entry(patient_ref, date, category, cost)
    if problems:
        print("Entry refused:")
        for problem in problems:
            print("- " + problem)
        # Return the unchanged list on refusal, so its length stays the same.
        return appointments

    appointments.append({
        "patient_ref": patient_ref,
        "date": date,
        "category": category,
        "cost": float(cost),
    })
    return appointments


def total_by_category(appointments):
    # Calculate spending totals for each category.
    totals = {category: 0.0 for category in VALID_CATEGORIES}
    for appointment in appointments:
        category = appointment["category"]
        totals[category] += float(appointment["cost"])
    return totals


def save(appointments, file_path="appointments.csv"):
    # Save appointments to a file.
    import csv

    fields = ["patient_ref", "date", "category", "cost"]
    with open(file_path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(appointments)


def load(file_path="appointments.csv"):
    # Reopen appointments from a file.
    import csv

    try:
        handle = open(file_path, "r", newline="", encoding="utf-8")
    except FileNotFoundError:
        return []

    appointments = []
    with handle:
        for row in csv.DictReader(handle):
            problems = check_entry(
                row.get("patient_ref"),
                row.get("date"),
                row.get("category"),
                row.get("cost"),
            )
            if problems:
                print("Row refused:")
                for problem in problems:
                    print("- " + problem)
                continue

            appointments.append({
                "patient_ref": row["patient_ref"],
                "date": row["date"],
                "category": row["category"],
                "cost": float(row["cost"]),
            })

    return appointments
