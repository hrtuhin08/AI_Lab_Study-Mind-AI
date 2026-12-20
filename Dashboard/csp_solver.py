"""Unit-hour CSP with earliest-deadline-first ordering and capacity checks."""

from datetime import timedelta, date


from smart_priority import priority
from feasibility import check_deadline


def solve(tasks, settings, now):
    # Every unit shares the same availability. Each deadline prefix must fit.
    today = now.date()
    slots = []
    rows = []
    checks = []
    day = today
    needed = 0
    for task in sorted(tasks, key=lambda t: (t["due"], -priority(t, today))):
        due = date.fromisoformat(task["due"])
        while day < due:
            if (
                day.weekday() not in settings["off"]
                and day.isoformat() not in settings["blocked"]
            ):
                hours = [
                    h
                    for h in sorted(settings["hours"])
                    if day > today
                    or now.replace(hour=h, minute=0, second=0, microsecond=0) >= now
                ]
                slots.extend((day.isoformat(), h) for h in hours[: settings["limit"]])
            day += timedelta(days=1)
        needed += task["hours"]
        check_deadline(checks, task, needed, slots)
        for d, h in slots[len(rows) : len(rows) + task["hours"]]:
            rows.append(
                {
                    "Date": d,
                    "Time": f"{h:02}:00 - {h+1:02}:00",
                    "Subject": task["name"],
                    "Deadline": task["due"],
                }
            )
    # Never label a partial routine as valid.
    return (rows if len(rows) == needed else []), checks
