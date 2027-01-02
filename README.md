<p align="center"><a href="https://taza.ae/research/studies/dubai-rain-in-a-day/?utm_source=github&utm_medium=referral&utm_campaign=dubai-rain-in-a-day&utm_content=cover"><img src="cover.jpg" alt="At the coastal grid point in 2024 the three wettest dates accounted for 85.82% of the year, but the wettest three consecutive dates accounted for 46.36%." width="100%"></a></p>

# Did Dubai’s rain fall in one spell?

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25669070.svg)](https://doi.org/10.5281/zenodo.25669070) &nbsp; **1941 – 2025** · [Read the study on Taza](https://taza.ae/research/studies/dubai-rain-in-a-day/) · [Research library](https://taza.ae/research/studies/)

**[Try the interactive comparison](https://taza.ae/research/desk/dubai-rain-in-a-day/explore.html)** · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-rain-in-a-day) · [Notebook](study.ipynb) · [Source CSV](data.csv) · [Method](METHOD.md) · [العربية](#بالعربية)

**The rain at Dubai’s coastal grid point on 16 April 2024 exceeded the entire annual total in 65 of the 85 years in this study.** The ERA5 estimate for that Tuesday was 121.8 mm. Even so, the day accounted for less than half the rain that fell there in 2024.

To find most of the rest, turn the calendar back to March and February. Three dates in three different months supplied **85.82%** of the year’s rain. Put the dates back in sequence and the wettest three days in a row supplied **46.36%**. That difference matters whenever a headline says how much rain Dubai got “in three days”.

[Every peak and three-day window](analysis/three-days.csv) · [Four points and four time samples](analysis/periods.csv) · [Calculations and checks](analysis/README.md)

## How February and March changed the April story

At the coastal point, 9 March alone brought an estimated 85.8 mm. That already exceeded the median for an entire year, 64.4 mm. By the time the April rain arrived, two of the three largest daily totals of 2024 were on the books.

| Coastal grid point in 2024 | Rain | Share of 273.7 mm |
|---|---:|---:|
| 12 February | 27.3 mm | 9.97% |
| 9 March | 85.8 mm | 31.35% |
| 16 April | 121.8 mm | 44.50% |
| **Three dates together** | **234.9 mm** | **85.82%** |
| Remaining 363 days | 38.8 mm | 14.18% |

![Three dates provided 234.9 mm in 2024. The largest consecutive three-day total was 126.9 mm on 15–17 April.](analysis/three-dates.svg)

The next year illustrates how easily a percentage can mislead. On 19 December 2025 the same point received an estimated 26.5 mm. That was less than the third-largest day of 2024, yet it supplied **67.09%** of 2025’s 39.5 mm. Over the full record just four years saw a single day supply at least half the rain. They were 1980, 1993, 2000 and 2025.

## How often can three days carry half a year?

Taza ranked every Dubai calendar day at each of four ERA5 grid points for each complete year from 1941 through 2025. Then we moved a three-day window through each year, one day at a time. The first calculation measures how concentrated the rain was. The second keeps the dates together.

| At the coastal point | Median share of annual rain | Years reaching at least half |
|---|---:|---:|
| Single wettest day | 26.38% | 4 of 85 |
| Wettest three consecutive days | 38.05% | 26 of 85 |
| Three wettest days anywhere in the year | 54.55% | 55 of 85 |

In **29 years**, selecting dates from different parts of the calendar made the difference between reaching half and falling short. In only five years did the best consecutive stretch capture as much rain as the top three dates.

![Of 85 coastal years, 26 reached half the total within three consecutive dates, 29 required dates outside a single window and 30 fell short even with the top three.](analysis/calendar.svg)

## Four views of the same day

All four points agree on the three leading dates of 2024, in the same order. Only the western coastal point crossed 50% during 15–17 April. It did so by a quarter of a millimetre. The precision of that margin tells us how close the arithmetic was to the threshold. A rain gauge on the ground could easily give a different answer.

| ERA5 point | 16 April 2024 | 15–17 April as % of 2024 | Median share of three wettest dates, 1941–2025 | Median share of best consecutive stretch |
|---|---:|---:|---:|---:|
| Coast | 121.8 mm | 46.36% | 54.55% | 38.05% |
| West coast | 136.8 mm | 50.09% | 60.71% | 40.74% |
| Suburbs | 134.8 mm | 47.01% | 56.07% | 38.35% |
| Inland | 142.3 mm | 44.79% | 56.51% | 38.54% |

These points sit about one grid step apart, roughly 25 to 28 km. The two coastal cells include sea. The [grid definitions](https://github.com/taza-ae/dubai-climate/blob/f977508e8b3fce16d9433938e0bd4a431b3c3958/METHOD.md#the-grid-points) give their coordinates and land shares. The four estimates share the same underlying weather model.

## What if we leave 2024 out?

The coastal split survives. Across the other 84 years, the median share of the three wettest dates is **54.26%**, compared with **37.88%** for consecutive dates. Restricting the calculation to 1991–2020 gives 57.83% and 39.61%.

There is another way to read the long record. Add up the rain on the three leading dates of every year and divide by all the rain in the 85 years. Those 255 dates account for **55.73%** of the total. Taking the best consecutive stretch each year gives **41.21%**. Here a wet year carries more weight. The medians above give each year one vote.

For a story about a particular storm, keep the dates beside the amounts. A calendar window may combine separate bursts or cut a long storm short. ERA5 estimates precipitation across a grid, while street flooding also depends on conditions the table does not measure. These figures cannot establish a local gauge record or a flood return period.

## بالعربية

<p dir="rtl" lang="ar">عند نقطة الشبكة الساحلية في دبي، قدّر نموذج ERA5 أمطار ١٦ أبريل ٢٠٢٤ بنحو ١٢١٫٨ ملم. تجاوزت هذه الكمية مجموع أمطار سنة كاملة في ٦٥ سنة من أصل ٨٥ سنة بين ١٩٤١ و٢٠٢٥، لكنها مثّلت ٤٤٫٥٪ فقط من أمطار عام ٢٠٢٤.</p>

<p dir="rtl" lang="ar">بلغت حصة الأيام الثلاثة الأكثر مطراً في ٢٠٢٤، وهي ١٢ فبراير و٩ مارس و١٦ أبريل، ٨٥٫٨٢٪ من مجموع السنة. أما أعلى حصة لثلاثة أيام متتالية فبلغت ٤٦٫٣٦٪ بين ١٥ و١٧ أبريل. وعلى امتداد السجل بلغ مجموع الأيام الثلاثة الأكثر مطراً نصف أمطار السنة على الأقل في ٥٥ سنة. وعند اشتراط تتابع الأيام انخفض العدد إلى ٢٦ سنة. وقد تختلف القياسات المحلية عن تقديرات الشبكة.</p>

## The figures in brief

At Dubai’s coastal grid point, the three wettest days together accounted for a median 54.55% of annual rainfall over 85 complete years.

On 16 April 2024 the coastal estimate reached 121.8 mm, or 44.5% of the year’s 273.7 mm. The top three days accounted for 85.82% that year. In 2025 the single wettest day took a larger share, 67.09%, despite a much smaller volume.

![How much rain fell on 16 April?. Share of 2024 precipitation at four Dubai grid points, %](chart.png)


### One day compared with entire years

At the coastal grid point, ERA5 puts 16 April 2024 at 121.8 mm. The closest annual totals on either side were 117.0 mm in 1993 and 126.8 mm in 1983. The entire year of 2024 reached 273.7 mm, the highest annual estimate in the coastal series.

![One day compared with entire years](analysis/extra/chart.svg)

## Try it with your own selection

**[One wet spell or three separate dates?](https://taza-ae-dubai-data-desk.static.hf.space/dubai-rain-in-a-day/explore.html)**. Select any complete year in the series. Compare the largest three days with the wettest three consecutive dates. The explorer lets you copy a link to that selection or download its table. To work offline, save [explore.html](explore.html) and [cover.jpg](cover.jpg) in one directory.

## Questions readers ask

**Can a year be drier but more concentrated?**

Yes. The wettest date accounted for 67.09% of the 39.5 mm coastal estimate in 2025. In 2024 the fraction was smaller even though the day delivered 121.8 mm.

**Does a three-day window measure one storm?**

It measures three calendar dates in Dubai time. A storm could cross midnight, several events could occur inside the window and a storm crossing New Year could be split across annual files.

## What is in this release

[Main CSV](data.csv) · [JSON](records.json) · [Parquet](data.parquet) · [Field guide](DATA-DICTIONARY.md) · [Table schemas](datapackage.json)

- [periods](analysis/periods.csv) · 16 rows
- [three-days](analysis/three-days.csv) · 340 rows

[Detailed methods](analysis/README.md) · [Versioned inputs](sources.json) · [Run a focused calculation](study.ipynb) · [What changed](CHANGELOG.md)

### Reproduce the figures

For each of four ERA5 points and each complete Dubai calendar year rank the local days by total precipitation. Divide the largest one, three and seven daily sums by the annual total. The selected days can be far apart. Ties use the earliest date. Exclude partial 1940 and 2026. The headline uses the median of the 85 annual fractions at coast (25.25° N, 55.25° E), giving every year equal weight.

Contains modified Copernicus Climate Change Service information 2026. Neither the European Commission nor ECMWF is responsible for any use that may be made of the Copernicus information or data it contains. [ERA5](https://doi.org/10.24381/cds.adbb2d47), [Open-Meteo](https://doi.org/10.5281/zenodo.7970649), Google ARCO-ERA5 and [Taza grid definitions](https://github.com/taza-ae/dubai-climate/blob/main/DATA.md). For the April event see [ECMWF’s analysis](https://www.ecmwf.int/en/newsletter/180/news/unprecedented-rainfall-united-arab-emirates).

ERA5 is a grid estimate. A coastal cell includes sea, and a local gauge can record a different total. A high fraction in a dry year can reflect a small denominator. These statistics do not estimate flood risk.

Run from the project directory with Python 3.9 or later. See [METHOD.md](METHOD.md) for inputs and the offline procedure.

```sh
python3 build.py --check
python3 analysis/reproduce.py --check
python3 analysis/extra/plot.py --check
```

## For editors

**At the coastal grid point in 2024 the three wettest dates accounted for 85.82% of the year, but the wettest three consecutive dates accounted for 46.36%.** This finding covers 1941 – 2025. Keep the sample definition and the time period with any extract.

[Print PNG](chart.png) · [Editable chart](chart.svg) · [Calendar](analysis/calendar.svg) · [Chart](analysis/extra/chart.svg) · [Three dates](analysis/three-dates.svg) · [Cover](cover.jpg) · [Newsroom kit](https://taza-ae-dubai-data-desk.static.hf.space/dubai-rain-in-a-day/dubai-rain-in-a-day.zip)

Taza’s published analysis and artwork use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code uses [MIT](LICENSE). The tables use **CC BY 4.0**. See [original provider credits and rights](NOTICE.md) and indicate changes.

Suggested source line

> [Taza Research (taza.ae)](https://taza.ae/research/studies/dubai-rain-in-a-day/), [Did Dubai’s rain fall in one spell?](https://doi.org/10.5281/zenodo.25669070), 1941 – 2025. Data from Copernicus Climate Change Service · ERA5 via Open-Meteo.

To embed the graphic with a source link, paste this into your page or host [the HTML file](embed.html).

```html
<iframe src="https://taza.ae/research/desk/dubai-rain-in-a-day/embed.html" title="How much of Dubai’s rain falls in a day?" width="100%" height="680" style="border:0" loading="lazy" referrerpolicy="no-referrer"></iframe>
<p>Source · <a href="https://taza.ae/research/studies/dubai-rain-in-a-day/">Taza Research (taza.ae)</a> · Did Dubai’s rain fall in one spell?<br>Data from Copernicus Climate Change Service · ERA5 via Open-Meteo.</p>
```

## For data users

[Story metadata](story.json) includes source, period, units through the schema, caveats, credit and reuse terms. [tables.json](tables.json) lists additional files with checksums. Link readers to the study when displaying a number.

```python
import json
from urllib.request import urlopen

study = json.load(urlopen("https://raw.githubusercontent.com/taza-ae/dubai-rain-in-a-day/main/story.json"))
rows = json.load(urlopen(study["json"]))
assert len(rows) == study["rows"]
print(study["credit"], "https://taza.ae/research/studies/dubai-rain-in-a-day/")
print(study["limitations"], rows[0])
```

## About Taza

[Taza](https://taza.ae/) publishes a free map of Dubai homes and open research on the city. Browse [all studies and interactive tools](https://taza-ae-dubai-data-desk.static.hf.space/) or read [the data catalog](https://taza-ae-dubai-data-desk.static.hf.space/catalog.json).

[When Dubai built up, where did green cover and light grow together?](https://github.com/taza-ae/dubai-growth-from-orbit) · [When dust and low visibility overlap at Dubai International](https://github.com/taza-ae/dubai-airport-visibility)
