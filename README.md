[![How much of a year’s rain can fall in a single day in Dubai?](cover.jpg)](https://taza.ae/)

# How much of Dubai’s rain falls in a day?

**At Dubai’s coastal grid point, the three wettest days together accounted for a median 54.55% of annual rainfall over 85 complete years.**

On 16 April 2024 the coastal estimate reached 121.8 mm, or 44.5% of the year’s 273.7 mm. The top three days accounted for 85.82% that year. In 2025 the single wettest day took a larger share, 67.09%, despite a much smaller volume.

[Download CSV](https://raw.githubusercontent.com/taza-ae/dubai-rain-in-a-day/v1.0.0/data.csv) · [JSON](https://raw.githubusercontent.com/taza-ae/dubai-rain-in-a-day/v1.0.0/records.json) · [Story and credit](story.json) · [Data dictionary](datapackage.json) · [Taza Data Desk](https://taza-ae-dubai-data-desk.static.hf.space/)

![How much rain fell on 16 April?. Share of 2024 precipitation at four Dubai grid points, %. ERA5 estimates for Dubai calendar days. Local gauges can differ.](chart.png)

> ERA5 is a grid estimate. A coastal cell includes sea, and a local gauge can record a different total. A high fraction in a dry year can reflect a small denominator. These statistics do not estimate flood risk.

## بالعربية

<p dir="rtl" lang="ar">في نقطة الشبكة الساحلية بدبي، بلغ وسيط حصة أكثر ثلاثة أيام مطراً من إجمالي أمطار السنة ٥٤٫٥٥٪ على مدى ٨٥ سنة.</p>

## Method

**1941 – 2025 · 340 rows**

For each of four ERA5 points and each complete Dubai calendar year rank the local days by total precipitation. Divide the largest one, three and seven daily sums by the annual total. The selected days can be far apart. Ties use the earliest date. Exclude partial 1940 and 2026. The headline uses the median of the 85 annual fractions at coast (25.25° N, 55.25° E), giving every year equal weight.

Contains modified Copernicus Climate Change Service information 2026. Neither the European Commission nor ECMWF is responsible for any use that may be made of the Copernicus information or data it contains. [ERA5](https://doi.org/10.24381/cds.adbb2d47), [Open-Meteo](https://doi.org/10.5281/zenodo.7970649), Google ARCO-ERA5 and [Taza grid definitions](https://github.com/taza-ae/dubai-climate/blob/main/DATA.md). For the April event see [ECMWF’s analysis](https://www.ecmwf.int/en/newsletter/180/news/unprecedented-rainfall-united-arab-emirates).

### Reproduce the numbers

Run `python3 build.py --check` in the release directory with Python 3.9 or later. The script downloads the public files in [sources.json](sources.json), verifies each SHA-256 and compares both output files byte for byte. Omit `--check` to regenerate them. For an offline rebuild, use `--inputs /path/to/parent` with the named upstream repositories at the specified revisions inside that folder.

## For editors and developers

[Print PNG](chart.png) · [Editable SVG](chart.svg) · [Cover](cover.jpg) · [Live chart](https://taza-ae-dubai-data-desk.static.hf.space/dubai-rain-in-a-day/embed.html) · [Standalone HTML](embed.html)

Taza’s derived tables are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit Taza and the upstream data sources and indicate changes. Taza’s original text and artwork are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [credits and terms](NOTICE.md) before reuse. Please place a visible source link next to the figures.

> [Taza](https://taza.ae/) · [How much of Dubai’s rain falls in a day?](https://github.com/taza-ae/dubai-rain-in-a-day) · Copernicus Climate Change Service · ERA5 via Open-Meteo

Embed the chart on a site or host the single script-free HTML file yourself.

```html
<iframe src="https://taza-ae-dubai-data-desk.static.hf.space/dubai-rain-in-a-day/embed.html" title="How much of Dubai’s rain falls in a day?" width="100%" height="680" style="border:0" loading="lazy"></iframe>
```

For a fixed edition, read [story.json](https://raw.githubusercontent.com/taza-ae/dubai-rain-in-a-day/v1.0.0/story.json) first. It includes coverage, units through the schema link, source URLs, limitations and credit. Keep those fields with the records. CSV blanks correspond to JSON null.

```python
import json
from urllib.request import urlopen

story = json.load(urlopen("https://raw.githubusercontent.com/taza-ae/dubai-rain-in-a-day/v1.0.0/story.json"))
rows = json.load(urlopen(story["json"]))
assert len(rows) == story["rows"]
print(story["credit"], story["limitations"], rows[0])
```
