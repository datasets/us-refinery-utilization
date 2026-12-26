#!/usr/bin/env python3
"""How hard US refineries run and how much fuel the US uses, weekly since 1991, from the US Energy Information Administration.

pip install xlrd==2.0.1
python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
"""
import csv, datetime, gzip, re, sys, time, urllib.request
from pathlib import Path
import xlrd
ROOT = Path(__file__).resolve().parent.parent
live = "--offline" not in sys.argv
def workbook(url):
    raw_file = ROOT / "archive" / (url.rsplit("/", 1)[1].lower() + ".gz")
    if live:
        req = urllib.request.Request(url, headers={"User-Agent": "DataHub (+https://datahub.io)"})
        for i in range(5):
            try: raw = urllib.request.urlopen(req, timeout=180).read(); break
            except OSError:
                if i == 4: raise
                time.sleep(15 * (i + 1))
        raw_file.write_bytes(gzip.compress(raw, 9, mtime=0))
    book = xlrd.open_workbook(file_contents=gzip.decompress(raw_file.read_bytes())); s = book.sheet_by_name("Data 1")
    days = [xlrd.xldate_as_datetime(s.cell_value(r, 0), book.datemode).date().isoformat() for r in range(3, s.nrows)]
    out = {}
    for c in range(1, s.ncols):
        h = re.sub(r"\s+", " ", str(s.cell_value(2, c))).strip(); assert h not in out, ("heading twice", h)
        out[h] = {d: s.cell_value(r + 3, c) for r, d in enumerate(days) if s.cell_type(r + 3, c) == xlrd.XL_CELL_NUMBER}
    return days, out
def write(name, rows):
    with open(ROOT / "data" / f"{name}.csv", "w", newline="") as h:
        w = csv.DictWriter(h, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
BASE = "https://www.eia.gov/dnav/pet/xls/"
REFINE, USE = "PET_PNP_WIUP_DCU_NUS_W.xls", "PET_CONS_WPSUP_K_W.xls"
D_, U = " (Thousand Barrels per Day)", "Weekly U.S. Product Supplied of "
# column: (workbook, heading, lowest and highest value believed)
COLS = {"refinery_use_pct": (REFINE, "Weekly U.S. Percent Utilization of Refinery Operable Capacity (Percent)", 40, 105),
        "crude_oil_refined": (REFINE, "Weekly U.S. Refiner Net Input of Crude Oil" + D_, 7, 22), "refinery_capacity": (REFINE, "Weekly U. S. Operable Crude Oil Distillation Capacity (Thousand Barrels per Calendar Day)", 13, 22),
        "gasoline_used": (USE, U + "Finished Motor Gasoline" + D_, 4, 12), "diesel_and_heating_oil_used": (USE, U + "Distillate Fuel Oil" + D_, 1.5, 7), "jet_fuel_used": (USE, U + "Kerosene-Type Jet Fuel" + D_, .1, 3.5),
        "propane_used": (USE, U + "Propane and Propylene" + D_, .2, 4), "heavy_fuel_oil_used": (USE, U + "Residual Fuel Oil" + D_, -.5, 3), "all_oil_products_used": (USE, U + "Petroleum Products" + D_, 11, 28)}
FIRST, START = "1991-02-08", {"propane_used": "2004-04-09"}; GAPS = {("all_oil_products_used", "1991-05-03")}; D = datetime.date.fromisoformat
got, days = {}, {}
for f in (REFINE, USE): days[f], got[f] = workbook(BASE + f)
lost = [h for f, h, *_ in COLS.values() if h not in got[f]]; assert not lost, ("headings or unit changed", lost)
assert days[REFINE][-1] == days[USE][-1], ("the two workbooks end on different weeks", days[REFINE][-1], days[USE][-1])
weeks = [d for d in days[USE] if d >= FIRST]
assert len(weeks) >= 1872 and weeks[0] == FIRST and all((D(b) - D(a)).days == 7 for a, b in zip(weeks, weeks[1:])), ("weeks missing", len(weeks), weeks[0], weeks[-1])
if live: assert (datetime.date.today() - D(weeks[-1])).days <= 21, ("source has stopped", weeks[-1])
rows = []
for d in weeks:
    r = {"week": d}
    for c, (f, h, lo, hi) in COLS.items():
        if d < START.get(c, FIRST): r[c] = ""; continue
        if (c, d) in GAPS: r[c] = ""; continue
        v = got[f][h].get(d); assert v is not None, ("blank", c, d)
        v = v if c.endswith("_pct") else v / 1000; assert lo <= v <= hi, ("implausible", c, d, v); r[c] = f"{v:.1f}" if c.endswith("_pct") else f"{v:.3f}"   # million barrels a day
    x = lambda c: float(r[c] or 0)
    assert abs(x("crude_oil_refined") / x("refinery_capacity") * 100 - x("refinery_use_pct")) < 8, ("use does not fit the crude refined and the capacity", r)
    assert x("gasoline_used") + x("diesel_and_heating_oil_used") + x("jet_fuel_used") + x("propane_used") + x("heavy_fuel_oil_used") < (x("all_oil_products_used") or 99), ("parts above the total", r)
    rows.append(r)
write("weekly", rows); print("weekly", len(rows), "rows to", rows[-1])
