# Did Dubai’s rain fall in one spell?

1941 – 2025 · Taza

## Main sample

For each of four ERA5 points and each complete Dubai calendar year rank the local days by total precipitation. Divide the largest one, three and seven daily sums by the annual total. The selected days can be far apart. Ties use the earliest date. Exclude partial 1940 and 2026. The headline uses the median of the 85 annual fractions at coast (25.25° N, 55.25° E), giving every year equal weight.

Contains modified Copernicus Climate Change Service information 2026. Neither the European Commission nor ECMWF is responsible for any use that may be made of the Copernicus information or data it contains. [ERA5](https://doi.org/10.24381/cds.adbb2d47), [Open-Meteo](https://doi.org/10.5281/zenodo.7970649), Google ARCO-ERA5 and [Taza grid definitions](https://github.com/taza-ae/dubai-climate/blob/main/DATA.md). For the April event see [ECMWF’s analysis](https://www.ecmwf.int/en/newsletter/180/news/unprecedented-rainfall-united-arab-emirates).

## Replication

From the repository root, run these commands with Python 3.9 or later and a current system time zone database. The scripts obtain only the source files they require. Instructions for local copies and supplementary tests are in [analysis/README.md](analysis/README.md).

```sh
python3 build.py --check
python3 analysis/reproduce.py --check
python3 analysis/extra/plot.py --check
```

The main build checks each input against [the pinned checksums](sources.json). Use `--inputs /path/to/parent` with `build.py` to read previously downloaded input repositories. Rebuilding from a later revision requires a new review of the selection and its coverage. The reference outputs include every row, even when the main chart shows only a subset.

## Interpretation

ERA5 is a grid estimate. A coastal cell includes sea, and a local gauge can record a different total. A high fraction in a dry year can reflect a small denominator. These statistics do not estimate flood risk.

Can a year be drier but more concentrated?

Yes. The wettest date accounted for 67.09% of the 39.5 mm coastal estimate in 2025. In 2024 the fraction was smaller even though the day delivered 121.8 mm.

## Detailed checks

The two ways to count three days · [Calculations, input files and field notes](analysis/README.md) · [Reuse conditions](NOTICE.md)
