# The two ways to count three days

From the repository root, run `python3 analysis/reproduce.py --check` with Python 3.9 or later. The script reads [the source manifest](../sources.json), verifies the SHA-256 of the public daily archive and cross-checks all 340 point-years against [the main table](../data.csv). Add `--inputs /path/to/parent` for a local copy at `dubai-climate/data/daily.csv.gz` below that folder. Omit `--check` to write both CSVs and both SVGs.

## Reading the files

- [three-days.csv](three-days.csv) has 340 rows. Each point-year includes annual rain, dates and depths of the three largest days, their combined depth and share (`ranked`), and the fewest days in descending order to reach at least half (`ranked_days_to_half`). The `window` fields describe the highest sum of three adjacent local dates in that year. The three daily values are in calendar order. A value of 1 in `window_half` means the window reached at least half.
- [periods.csv](periods.csv) has 16 rows. Each point has the full period, that period without 2024, 1991–2020 and 2001–2025. These overlapping selections describe sensitivity to the period. Fields ending in `_half` count years. The `same_total` column counts exact equality between ranked and consecutive sums. Percentages labelled `pooled` divide the sum of the selected depths by the sum of annual depths.
- [three-dates.svg](three-dates.svg) and [calendar.svg](calendar.svg) use the coastal rows. Read the latter left to right, with ten years per full row.

## Boundary decisions

The unit of calculation is 0.1 mm. Each year has 365 or 366 unique Dubai dates. The earliest date or earliest window wins ties. The last window starts on 29 December. No window crosses New Year. Shares use the full annual amount, including daily values below 1 mm. Medians use unrounded ratios and average the middle pair for even samples. The annual table keeps the three leading dates even if a trailing amount is zero.

The 65-year comparison counts coastal years with annual rainfall strictly below the coastal daily depth on 16 April 2024. Four grid points share one model and weather systems can cross the grid. Treat them as separate views.

Contains modified Copernicus Climate Change Service information 2026. Neither the European Commission nor ECMWF is responsible for any use that may be made of the Copernicus information or data it contains. [ERA5](https://doi.org/10.24381/cds.adbb2d47) via [Open-Meteo](https://doi.org/10.5281/zenodo.7970649). Taza prepared the daily estimates and this analysis. See [credits](../NOTICE.md).
