"""Rebuild supplementary tables and figures from the release's pinned inputs. Python 3.9+."""
import argparse
import calendar
import csv
import gzip
import hashlib
import io
import json
from collections import defaultdict
from datetime import date, timedelta
from decimal import Decimal as D
from html import escape
from itertools import accumulate
from pathlib import Path
from statistics import median
from urllib.request import urlopen
from xml.etree import ElementTree

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--inputs", type=Path, help="Directory of local source repositories")
parser.add_argument("--base", type=Path, default=HERE.parent, help="Directory containing sources.json and data.csv")
parser.add_argument("--check", action="store_true", help="Verify the tables and artwork without writing")
args = parser.parse_args()
sources = json.loads((args.base / "sources.json").read_text(encoding="utf-8"))
with (args.base / "data.csv").open(encoding="utf-8") as file:
    reference = list(csv.DictReader(file))


def read(i):
    s = sources[i]
    if args.inputs:
        raw = (args.inputs / s["repository"].rsplit("/", 1)[-1] / s["path"]).read_bytes()
    else:
        with urlopen(s["url"], timeout=90) as response:
            raw = response.read()
    if hashlib.sha256(raw).hexdigest() != s["sha256"]:
        raise ValueError("Unexpected source checksum for " + s["path"])
    if s["path"].endswith(".gz"):
        raw = gzip.decompress(raw)
    return csv.DictReader(io.StringIO(raw.decode("utf-8-sig")))


def output(name, content):
    if args.check:
        if (HERE / name).read_bytes() != content.encode("utf-8"):
            raise ValueError("Rebuild differs for " + name)
        print(name, "verified")
    else:
        (HERE / name).write_bytes(content.encode("utf-8"))


def table(name, rows):
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    output(name + ".csv", buf.getvalue())


def pct(n, total):
    return round(100 * n / total, 2)


ink, slate, line = "#142e3a", "#506873", "#ccdadc"
sea, orange = "#006b68", "#ba451d"


class Chart:
    def __init__(self, h, tag, title, sub):
        self.h = h
        self.parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{h}" viewBox="0 0 1000 {h}" role="img" aria-labelledby="title desc">',
                      f'<title id="title">{escape(title)}</title><desc id="desc">{escape(sub)}</desc>',
                      '<g font-family="Arial, Helvetica, sans-serif">']
        self.box(0, 0, 1000, h, "#fcfbf7")
        self.box(40, 27, 24, 5, orange)
        self.text(76, 35, tag, 17, sea, 700)
        self.text(40, 83, title, 35, ink, 700)
        self.text(40, 118, sub, 21, slate)

    def text(self, x, y, s, size=19, color=ink, weight=400, anchor="start"):
        self.parts.append(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(s))}</text>')

    def box(self, x, y, w, h, color):
        assert w >= 0 and h >= 0 and y + h <= self.h and x + w <= 1000
        self.parts.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{color}"/>')

    def save(self, name, credit):
        self.box(40, self.h - 52, 920, 1, line)
        self.text(40, self.h - 20, credit, 16, slate)
        self.text(960, self.h - 20, "taza.ae", 18, sea, 700, "end")
        self.parts.append("</g></svg>")
        svg = "\n".join(self.parts) + "\n"
        ElementTree.fromstring(svg)
        output(name + ".svg", svg)

# Work in tenths of a millimetre to compare exact half-year totals.
daily = defaultdict(dict)
for row in read(0):
    d = date.fromisoformat(row["date"])
    if 1941 <= d.year <= 2025:
        group = daily[row["point"], d.year]
        amount = D(row["precip_mm"]) * 10
        assert d not in group and amount == int(amount) and amount >= 0
        group[d] = int(amount)

years = []
for ref in reference:
    point, y = ref["point"], int(ref["year"])
    rain = daily[point, y]
    dates = sorted(rain)
    assert len(rain) == 365 + calendar.isleap(y)
    order = sorted(dates, key=lambda d: -rain[d])
    total = sum(rain.values())
    top = [rain[d] for d in order[:3]]
    windows = [sum(rain[d] for d in dates[i:i+3]) for i in range(len(rain)-2)]
    best = max(windows)
    start = dates[windows.index(best)]
    n = next(i for i, s in enumerate(accumulate(rain[d] for d in order), 1) if 2*s >= total)
    assert top[0] <= best <= sum(top) <= total
    assert (2*sum(top) >= total) == (n <= 3)
    assert dates[0].year == y and order[0].isoformat() == ref["peak_date"]
    assert total / 10 == float(ref["rain_mm"]) and top[0] / 10 == float(ref["peak_mm"])
    assert pct(sum(top), total) == float(ref["three_days_pct"])
    years.append(dict(point=point, year=y, annual_mm=total/10, peak_date=order[0],
                      peak_mm=top[0]/10, second_date=order[1], second_mm=top[1]/10,
                      third_date=order[2], third_mm=top[2]/10, ranked_mm=sum(top)/10,
                      ranked_pct=pct(sum(top), total), ranked_days_to_half=n,
                      window_start=start, window_end=start+timedelta(days=2), window_mm=best/10,
                      window_day1_mm=rain[start]/10, window_day2_mm=rain[start+timedelta(days=1)]/10,
                      window_day3_mm=rain[start+timedelta(days=2)]/10, window_pct=pct(best, total), window_half=int(2*best >= total)))
assert len(years) == len(daily) == 340
table("three-days", years)

summaries = []
for point in sorted({r["point"] for r in years}):
    for label, first, last, skip in [("all", 1941, 2025, None), ("omit_2024", 1941, 2025, 2024),
                                     ("1991-2020", 1991, 2020, None), ("2001-2025", 2001, 2025, None)]:
        rows = [r for r in years if r["point"] == point and first <= r["year"] <= last and r["year"] != skip]
        def values(key):
            return [r[key] for r in rows]

        def fractions(key):
            return [D(str(r[key])) / D(str(r["annual_mm"])) for r in rows]

        def ratio(key):
            return pct(sum(map(str_decimal, values(key))), sum(map(str_decimal, values("annual_mm"))))

        def str_decimal(x):
            return D(str(x))

        summaries.append(dict(point=point, sample=label, years=len(rows), median_annual_mm=median(map(str_decimal, values("annual_mm"))),
                              median_peak_pct=pct(median(fractions("peak_mm")), 1),
                              median_ranked_pct=pct(median(fractions("ranked_mm")), 1),
                              median_window_pct=pct(median(fractions("window_mm")), 1),
                              pooled_ranked_pct=ratio("ranked_mm"), pooled_window_pct=ratio("window_mm"),
                              one_day_half=values("ranked_days_to_half").count(1),
                              ranked_half=sum(n <= 3 for n in values("ranked_days_to_half")),
                              window_half=sum(values("window_half")),
                              same_total=sum(r["ranked_mm"] == r["window_mm"] for r in rows)))
table("periods", summaries)

coast = [r for r in years if r["point"] == "coast"]
event = next(r for r in coast if r["year"] == 2024)
assert sum(r["annual_mm"] < event["peak_mm"] for r in coast) == 65
assert sum(r["window_half"] for r in coast) == 26
assert sum(r["ranked_days_to_half"] <= 3 for r in coast) == 55
credit = "Taza  /  Modified Copernicus Climate Change Service information 2026 · ERA5 via Open-Meteo"
c = Chart(525, "DUBAI   /   COASTAL GRID POINT     •     2024", "Three dates in three months took 86% of the rain",
          "The wettest three consecutive days accounted for 46%. Both bars use the same annual total.")
x0, w = 40, 920
for i, (caption, key, details) in enumerate([
    ("Three wettest dates", "ranked", ["12 Feb", "9 Mar", "16 Apr"]),
    ("Wettest three-day stretch", "window", ["15 Apr", "16 Apr", "17 Apr"])]):
    y = 202 + 147*i
    amounts = ([event[k] for k in ("third_mm", "second_mm", "peak_mm")] if not i
               else [event[f"window_day{j}_mm"] for j in (1, 2, 3)])
    c.text(x0, y-17, caption, 23, ink, 700)
    c.text(960, y-17, f'{event[key+"_mm"]} mm   /   {event[key+"_pct"]:.2f}%', 22, sea, 700, "end")
    c.box(x0, y, w, 45, "#e3e9e9")
    x = x0
    for amount, color in zip(amounts, [sea, "#35998f", orange] if not i else [sea, orange, "#35998f"]):
        width = w * amount / event["annual_mm"]
        c.box(x, y, width, 45, color)
        x += width
    c.text(x0, y+77, "       +       ".join(f"{d}   {a} mm" for d, a in zip(details, amounts)), 19)
c.box(40, 441, 14, 14, orange)
c.text(62, 454, "16 April", 18, ink)
c.box(178, 441, 14, 14, "#e3e9e9")
c.text(200, 454, "Rest of the year", 18)
c.text(960, 454, f'Annual total   {event["annual_mm"]} mm', 19, ink, 700, "end")
c.save("three-dates", credit)

c = Chart(643, "DUBAI   /   COASTAL GRID POINT     •     1941–2025", "When did three days deliver half a year’s rain?",
          "Each square is one year. Read across each row from the year on the left.")
colors = [sea, orange, "#d6dee0"]
def which(row):
    return 0 if row["window_half"] else (1 if row["ranked_days_to_half"] <= 3 else 2)

for i, r in enumerate(coast):
    col, row = i % 10, i // 10
    x, y = 122+43*col, 159+43*row
    if col == 0:
        c.text(40, y+26, r["year"], 20, ink, 700)
    c.box(x, y, 37, 37, colors[which(r)])
    if row == 8:
        c.text(x+18.5, y+25, str(r["year"])[2:], 16, ink if which(r) == 2 else "white", 700, "middle")
for i, (first, second) in enumerate([("Three consecutive days", "reached half the annual total."),
                                     ("The top three days reached half.", "No three-day stretch reached half."),
                                     ("Even the three wettest days", "fell short of half.")]):
    y = 194+131*i
    c.box(600, y-26, 27, 27, colors[i])
    c.text(645, y, f"{sum(which(r)==i for r in coast)} years", 28, ink, 700)
    c.text(600, y+35, first, 21)
    c.text(600, y+63, second, 21)
c.text(40, 570, "The last row covers 2021–25. Windows stay inside each Dubai calendar year.", 19, slate)
c.save("calendar", credit)
