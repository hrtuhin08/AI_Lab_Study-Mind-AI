from datetime import date, timedelta


def deadline_fields(a, b, item, today):
    kind = b.selectbox(
        "Deadline type",
        ["Exam", "Assignment"],
        index=int(item["kind"] == "Assignment"),
    )
    due = a.date_input(
        "Deadline",
        max(today + timedelta(days=1), date.fromisoformat(item["due"])),
        min_value=today + timedelta(days=1),
        max_value=today + timedelta(days=730),
    )
    return kind, due
