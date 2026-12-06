from clinic_tracker import VALID_CATEGORIES, load, total_by_category


def build_report(appointments):
    # Build a readable clinic spending report.
    totals = total_by_category(appointments)
    visits = {category: 0 for category in VALID_CATEGORIES}
    for appointment in appointments:
        visits[appointment["category"]] += 1

    total_visits = len(appointments)
    total_spend = sum(totals.values())
    largest_category = max(VALID_CATEGORIES, key=totals.get) if total_spend else "None"

    lines = [
        "CLINIC SPEND SUMMARY",
        "",
        "Category | Visits | Spend | Share",
        "--- | ---: | ---: | ---:",
    ]
    for category in VALID_CATEGORIES:
        share = (totals[category] / total_spend * 100) if total_spend else 0
        lines.append(
            "{} | {} | {:.2f} | {:.1f}%".format(
                category, visits[category], totals[category], share))

    lines.extend([
        "",
        "Grand visits: {}".format(total_visits),
        "Grand spend: {:.2f}".format(total_spend),
        "Largest cost driver: {}".format(largest_category),
    ])
    return "\n".join(lines)


if __name__ == "__main__":
    print(build_report(load("appointments_sample.csv")))
