# Table guide

Each of the 340 rows in [data.csv](data.csv) corresponds to the same object in [records.json](records.json). UTF-8, decimal point, comma separator. Empty cells represent unavailable values. Percentages are in units of 1%, so 12 means 12%. Percentage-point differences compare two rates.

| Field | Meaning |
| --- | --- |
| `point` | ERA5 point ID |
| `year` | Calendar year |
| `rain_mm` | Total precipitation, mm |
| `peak_date` | First date with maximum daily total |
| `peak_mm` | Largest day, mm |
| `one_day_pct` | Largest day as % of year |
| `three_days_pct` | Largest three days as % of year |
| `seven_days_pct` | Largest seven days as % of year |
| `days_at_least_1mm` | Days with at least 1 mm |

## Supplementary files

[Definitions and denominators](analysis/README.md) · [Machine-readable inventory](tables.json)

### [periods](analysis/periods.csv) · 16 rows

`point`, `sample`, `years`, `median_annual_mm`, `median_peak_pct`, `median_ranked_pct`, `median_window_pct`, `pooled_ranked_pct`, `pooled_window_pct`, `one_day_half`, `ranked_half`, `window_half`, `same_total`

### [three-days](analysis/three-days.csv) · 340 rows

`point`, `year`, `annual_mm`, `peak_date`, `peak_mm`, `second_date`, `second_mm`, `third_date`, `third_mm`, `ranked_mm`, `ranked_pct`, `ranked_days_to_half`, `window_start`, `window_end`, `window_mm`, `window_day1_mm`, `window_day2_mm`, `window_day3_mm`, `window_pct`, `window_half`
