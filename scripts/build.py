"""Build data/us-natural-gas-storage.csv from EIA's Weekly Natural Gas Storage Report history (archive/ngshistory.xls).
    pip install xlrd && python3 scripts/build.py

One row per week since 1 January 2010: working gas in underground storage in the Lower 48 states by region, billion
cubic feet, as EIA's latest estimates (EIA revises past weeks). Stops if the header changes, a week repeats, weeks
are not 7 days apart, or the regions do not add up to the total.
"""
import csv, datetime, pathlib
import xlrd

ROOT = pathlib.Path(__file__).resolve().parent.parent
HEADER = ["Week ending", "Source", "East Region", "Midwest Region", "Mountain Region", "Pacific Region",
          "South Central Region", "Salt", "NonSalt", "Total Lower 48"]
FIELDS = ["week_ending", "source", "east_bcf", "midwest_bcf", "mountain_bcf", "pacific_bcf", "south_central_bcf",
          "south_central_salt_bcf", "south_central_nonsalt_bcf", "total_bcf"]
SOURCES = {"Derived EIA Weekly Estimates": "derived estimate", "EIA-912": "EIA-912 survey"}


def fail(msg):
    raise SystemExit(f"build: {msg}")


book = xlrd.open_workbook(ROOT / "archive" / "ngshistory.xls")
s = book.sheet_by_name("html_report_history")
hi = next((i for i in range(s.nrows) if s.cell_value(i, 0) == "Week ending"), None)
if hi is None or s.row_values(hi)[:10] != HEADER:
    fail(f"header changed: {s.row_values(hi)[:10] if hi is not None else 'not found'}")
out, prev = [], None
for i in range(hi + 1, s.nrows):
    r = s.row_values(i)[:10]
    if r[0] == "":
        continue
    day = datetime.datetime(*xlrd.xldate_as_tuple(r[0], book.datemode)).date()
    if prev and (day - prev).days != 7:
        fail(f"{day}: {(day - prev).days} days after {prev}")
    if r[1] not in SOURCES:
        fail(f"{day}: unknown source {r[1]!r}")
    v = [int(x) for x in r[2:]]
    east, mid, mtn, pac, sc, salt, nonsalt, total = v
    # EIA rounds each region to whole Bcf, so sums can be 1-2 off
    if abs(east + mid + mtn + pac + sc - total) > 3 or abs(salt + nonsalt - sc) > 2:
        fail(f"{day}: regions {east + mid + mtn + pac + sc} vs total {total}; salt+nonsalt {salt + nonsalt} vs {sc}")
    out.append(dict(zip(FIELDS, [day.isoformat(), SOURCES[r[1]]] + v)))
    prev = day
with open(ROOT / "data" / "us-natural-gas-storage.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
    w.writeheader()
    w.writerows(out)
print(f"data/us-natural-gas-storage.csv: {len(out)} weeks, {out[0]['week_ending']} to {out[-1]['week_ending']}")
