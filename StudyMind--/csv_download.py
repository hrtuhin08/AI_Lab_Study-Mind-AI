import csv
from io import StringIO


def csv_data(rows):
    buf = StringIO()
    out = csv.writer(buf)
    out.writerow(rows[0].keys())
    for r in rows:
        out.writerow(
            ["'" + v if v.startswith(("=", "+", "-", "@")) else v for v in r.values()]
        )
    return buf.getvalue().encode("utf-8-sig")
