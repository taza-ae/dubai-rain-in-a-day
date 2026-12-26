"""Rebuild Taza tables from public, revision-pinned source files. Python 3.9+."""
import argparse
import calendar
import csv
import gzip
import hashlib
import io
import json
from collections import defaultdict
from datetime import date, datetime, time, timedelta
from decimal import Decimal
from itertools import accumulate
from pathlib import Path
from statistics import median
from urllib.request import urlopen
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
sources = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))

def read(index):
    spec = sources[index]
    if args.inputs:
        data = (args.inputs / spec["repository"].split("/")[-1] / spec["path"]).read_bytes()
    else:
        with urlopen(spec["url"], timeout=90) as response:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != spec["sha256"]:
        raise ValueError("Source checksum mismatch for " + spec["path"])
    if spec["path"].endswith(".gz"):
        data = gzip.decompress(data)
    return csv.DictReader(io.StringIO(data.decode("utf-8-sig")))

def compute():
    groups = defaultdict(dict)
    for r in read(0):
        y = int(r["date"][:4])
        if 1941 <= y <= 2025:
            days = groups[r["point"],y]
            assert r["date"] not in days
            days[r["date"]] = Decimal(r["precip_mm"])
    for (point,year), days in sorted(groups.items()):
        assert len(days) == 365+calendar.isleap(year)
        dates = sorted(days,key=lambda k:(-days[k],k))
        annual = sum(days.values())
        assert annual > 0
        def share(n):
            return round(100*float(sum(days[k] for k in dates[:n])/annual),2)
        yield dict(point=point, year=year, rain_mm=float(annual), peak_date=dates[0],
                   peak_mm=float(days[dates[0]]), one_day_pct=share(1), three_days_pct=share(3),
                   seven_days_pct=share(7), days_at_least_1mm=sum(v >= 1 for v in days.values()))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs",type=Path,help="Optional folder of local source repositories")
    parser.add_argument("--check",action="store_true",help="Compare output without writing")
    args = parser.parse_args()
    rows = list(compute())
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    outputs = {"data.csv":buf.getvalue(), "records.json":json.dumps(rows,ensure_ascii=False,allow_nan=False,indent=2)+"\n"}
    for name, content in outputs.items():
        if args.check:
            if (ROOT/name).read_bytes() != content.encode():
                raise ValueError("Difference in " + name)
        else:
            (ROOT/name).write_bytes(content.encode())
    if args.check:
        print(len(rows), "rows verified")
