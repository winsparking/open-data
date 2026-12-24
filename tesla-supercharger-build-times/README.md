# How Long Does It Take to Build a Tesla Supercharger?

Days from the start of construction to opening day for 3,215 U.S. Superchargers, by year and state, with 19 countries to compare. Published by [ChargingNear.me](https://chargingnear.me). Checked December 24, 2026.

Charts, full tables and answers: [chargingnear.me/data/supercharger-build-times](https://chargingnear.me/data/supercharger-build-times)

## Key findings

- **109 days is the middle time for a U.S. site that opened in 2026.** The fastest 10% took 36 days or less. The slowest 10% took 235 or more.
- **It used to be faster.** In 2017 the middle site took 50 days.
- **The permit adds months.** From permit to opening, the middle 2026 site took 352 days.
- **Idaho builds fastest** among states with 10 or more recent sites, at 35 days. New York is slowest at 164.
- **Finland takes 20 days, Norway 36 and Germany 82.** Canada takes 162 and Sweden 426.
- **137 U.S. sites are under construction now.** 69 have already passed the 109-day mark.

## By year, United States

| Year opened | Sites | Middle build time (days) | Fastest 10% | Slowest 10% | Permit to opening (days) |
|---|---|---|---|---|---|
| 2,014 | 84 | 32 | 14 | 73 | 82 |
| 2,015 | 99 | 33 | 11 | 73 | 82 |
| 2,016 | 80 | 42 | 12 | 72 | 126 |
| 2,017 | 114 | 50 | 18 | 91 | 118 |
| 2,018 | 130 | 63 | 16 | 147 | 179 |
| 2,019 | 137 | 87 | 25 | 172 | 182 |
| 2,020 | 202 | 92 | 24 | 236 | 227 |
| 2,021 | 280 | 60 | 18 | 129 | 167 |
| 2,022 | 352 | 68 | 21 | 156 | 192 |
| 2,023 | 459 | 78 | 28 | 191 | 212 |
| 2,024 | 382 | 120 | 37 | 289 | 314 |
| 2,025 | 442 | 106 | 41 | 277 | 445 |
| 2,026 | 434 | 109 | 36 | 235 | 352 |

## By country, sites opened since January 2025

| Country | Sites | Middle build time (days) |
|---|---|---|
| Finland | 14 | 20 |
| Norway | 37 | 36 |
| Thailand | 17 | 39 |
| Australia | 59 | 57 |
| Denmark | 12 | 58 |
| Austria | 13 | 64 |
| Turkey | 29 | 64 |
| France | 74 | 71 |
| Germany | 84 | 82 |
| Hungary | 11 | 86 |
| United Kingdom | 58 | 86 |
| United States | 876 | 108 |
| Romania | 10 | 135 |
| Italy | 22 | 156 |
| Poland | 15 | 160 |
| Canada | 68 | 162 |
| Spain | 28 | 220 |
| Taiwan | 14 | 252 |
| Sweden | 18 | 426 |

## Files

| File | Rows | What it holds |
|---|---|---|
| [build-times-by-year.csv](build-times-by-year.csv) | 13 | U.S. sites by the year they opened |
| [build-times-by-state.csv](build-times-by-state.csv) | 36 | States with 5 or more sites opened since January 2025 |
| [build-times-by-country.csv](build-times-by-country.csv) | 19 | Countries with 10 or more sites opened since January 2025 |
| [us-sites-opened-since-2025.csv](us-sites-opened-since-2025.csv) | 876 | One row per U.S. site |
| [us-sites-under-construction.csv](us-sites-under-construction.csv) | 132 | U.S. sites being built now, with days so far |

### Columns

- `median_build_days`: Days from the first sign of construction to opening, for the middle site
- `fastest_10pct_days / slowest_10pct_days`: One site in 10 was at least this fast, or at least this slow
- `median_permit_to_open_days`: Days from the first permit record to opening, for sites where a permit was found
- `construction_first_seen`: Date construction was first recorded
- `days_so_far`: Days since construction was first recorded, as of December 24, 2026

## How we counted

We used the dated status history of every Supercharger in the public tracker supercharge.info, from 2012 to December 24, 2026. The build time is the number of days between the first construction date and the opening date. Sites with no construction date, or with both on the same day, are left out.

## Limits

Drivers and volunteers report construction, so the first date can be days or weeks after the work began. That makes real build times a little longer. Permits are found for only some sites. Under-construction sites listed for more than 1,500 days are left out of the current list.

## Sources

- [supercharge.info change log](https://supercharge.info/changes)

## Load it

```python
import pandas as pd

df = pd.read_csv("https://raw.githubusercontent.com/winsparking/open-data/main/tesla-supercharger-build-times/build-times-by-year.csv")
```

The same tables are on [Hugging Face](https://huggingface.co/datasets/winsparking/tesla-supercharger-build-times).

## License and citation

CC BY 4.0. Use it for anything, and link back to the page above.

Cite as: ChargingNear.me, "How Long Does It Take to Build a Tesla Supercharger?," December 24, 2026, https://chargingnear.me/data/supercharger-build-times

See [Superchargers coming soon](https://chargingnear.me/superchargers/coming-soon) by state.
