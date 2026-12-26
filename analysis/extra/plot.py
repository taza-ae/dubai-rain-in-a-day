"""Run with Python 3.9+ to draw chart.svg, or with --check to verify it."""
import argparse
import csv
from html import escape
from pathlib import Path

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true")
parser.add_argument("--input", type=Path, default=here.parent / "three-days.csv")
args = parser.parse_args()
with args.input.open(encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

ink, muted, teal, clay, pale = "#132f3a", "#465e68", "#006d68", "#bb461e", "#cbd8d8"
svg = []


def text(x, y, value, size=20, color=ink, anchor="start", weight=400):
    svg.append(f'<text x="{x:.2f}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{escape(str(value))}</text>')


def rect(x, y, w, h, fill):
    assert w >= 0 and h >= 0 and x >= 0 and x + w <= 1040
    svg.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h}" fill="{fill}"/>')


def begin(height, tag, title, sub):
    svg.extend([f'<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="{height}" viewBox="0 0 1040 {height}" role="img" aria-labelledby="title desc">',
                f'<title id="title">{escape(title)}</title><desc id="desc">{escape(sub)}</desc>',
                '<rect width="100%" height="100%" fill="#fcfaf5"/>',
                '<g font-family="Arial, Helvetica, sans-serif">'])
    text(44, 43, tag, 17, teal, weight=700)
    text(44, 95, title, 37, weight=700)
    text(44, 133, sub, 21, muted)


def finish(height, credit):
    rect(44, height - 57, 952, 1, pale)
    text(44, height - 25, credit, 17, muted)
    text(996, height - 25, "taza.ae", 19, teal, "end", 700)
    svg.append("</g></svg>")
    result = ("\n".join(svg) + "\n").encode()
    chart = here / "chart.svg"
    if args.check:
        if result != chart.read_bytes():
            raise ValueError("Chart differs")
    else:
        chart.write_bytes(result)


annual = {int(r["year"]): float(r["annual_mm"]) for r in rows if r["point"] == "coast"}
peak = next(float(r["peak_mm"]) for r in rows if r["point"] == "coast" and r["peak_date"] == "2024-04-16")
assert sorted(annual) == list(range(1941, 2026))
assert peak == 121.8 and sum(v < peak for v in annual.values()) == 65
begin(705, "DUBAI     /     COASTAL GRID POINT     •     1941–2025", "65 years had less rain than one April day",
      "Each bar shows a full year of precipitation in millimetres at the same ERA5 grid point.")
for x, color, name in [(44, teal, "65 years below 121.8 mm"), (420, "#96b4c3", "20 years above 121.8 mm")]:
    rect(x, 169, 17, 17, color)
    text(x+28, 185, name)
for tick in range(0, 301, 50):
    y = 559-tick*1.1
    rect(97, y, 887, 1, pale)
    text(82, y+6, tick, 18, muted, "end")
for i, year in enumerate(sorted(annual)):
    x, value = 98+i*10.45, annual[year]
    rect(x, 559-value*1.1, 8.3, value*1.1, teal if value < peak else "#96b4c3")
    if i % 10 == 0:
        text(x+4, 590, year, 18, muted, "middle")
y = 559-peak*1.1
rect(97, y-1.5, 887, 3, clay)
rect(740, 176, 34, 3, clay)
text(785, 185, "16 April 2024", 20, clay, weight=700)
text(44, 627, "The full 2024 estimate was 273.7 mm, the highest annual total in these 85 years.", 20, ink)
assert max(annual, key=annual.get) == 2024 and annual[2024] == 273.7
finish(705, "Taza  /  Modified Copernicus Climate Change Service information 2026 · ERA5 via Open-Meteo")
