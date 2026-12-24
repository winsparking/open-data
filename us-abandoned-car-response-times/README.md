# How Long Until the City Deals With an Abandoned Car? 10 U.S. Cities

How many days 10 cities took to close 228,510 reports of abandoned cars made in 2025. Published by [Park Graph](https://parkgraph.com). Checked December 24, 2026.

Charts, full tables and answers: [parkgraph.com/data/abandoned-car-response-times](https://parkgraph.com/data/abandoned-car-response-times)

## Key findings

- **New York closes them fastest.** Half of all reports are closed within 5 hours. **Pittsburgh is slowest,** at 119 days.
- **Chicago takes 11 days, San Francisco 4, Washington 4 and Boston 17,** at the middle report.
- **The slow cases are very slow.** In Baton Rouge, 1 in 10 reports took 206 days or more.
- **Closed does not mean towed.** In San Francisco, 47% of reports ended because the car was gone when an officer arrived. About 7% say it was towed.
- **In New York, the plates decide who comes.** Police handle cars with plates and close half within 2 hours. Sanitation handles cars without plates and takes about 22 hours.

## All 10 cities

| Rank | City | Reports in 2025 | Days to close the middle report | Days for the slowest 10% | Closed within 7 days | Closed within 30 days |
|---|---|---|---|---|---|---|
| 1 | New York, NY | 106,359 | Under 1 | 2 | 100% | 100% |
| 2 | San Francisco, CA | 20,047 | 4 | 9 | 82% | 99% |
| 3 | Washington, DC | 5,604 | 4 | 25 | 66% | 93% |
| 4 | Kansas City, MO | 4,042 | 5 | 13 | 69% | 98% |
| 5 | Chicago, IL | 52,937 | 11 | 61 | 39% | 81% |
| 6 | Baltimore, MD | 13,544 | 13 | 63 | 32% | 75% |
| 7 | Boston, MA | 4,639 | 17 | 45 | 12% | 80% |
| 8 | Baton Rouge, LA | 744 | 31 | 206 | 30% | 49% |
| 9 | Oakland, CA | 17,417 | 79 | More than a year or still open | 20% | 35% |
| 10 | Pittsburgh, PA | 3,177 | 119 | More than a year or still open | 19% | 27% |

## Files

| File | Rows | What it holds |
|---|---|---|
| [abandoned-car-response-times.csv](abandoned-car-response-times.csv) | 10 | One row per city |
| [new-york-by-type.csv](new-york-by-type.csv) | 2 | New York, cars with and without plates |

### Columns

- `reports`: Reports of an abandoned vehicle on the street made in 2025, duplicates and canceled reports removed
- `median_days`: Days from report to close for the middle report. Reports still open count as not closed
- `slowest_10pct_days`: One report in 10 took at least this long. Blank means it is still open
- `pct_same_or_next_day / pct_within_7_days / pct_within_30_days`: Share closed within that time
- `pct_still_open`: Share with no close date

## How we counted

We read every 2025 abandoned vehicle report in each city's 311 records and measured the time from the report to the close date. We removed reports the city marked as duplicates or canceled. Kansas City publishes a close date with no time, so its times are good to the day. New Orleans was dropped because 61% of its closed reports have no close date.

## Limits

A closed report means the city finished with it. The car may have been towed, moved by its owner, gone on arrival, or found to be parked legally. Cities set their own rules for what counts as abandoned, usually 24 hours to 7 days without moving. Different rules make some gaps between cities larger.

## Sources

- [New York City 311](https://data.cityofnewyork.us/d/erm2-nwe9)
- [Chicago 311](https://data.cityofchicago.org/d/v6vf-nfxy)
- [San Francisco 311](https://data.sfgov.org/d/vw6y-z8j6)
- [Baltimore 311](https://data.baltimorecity.gov)
- [Boston 311](https://data.boston.gov/dataset/311-service-requests)
- [Washington, DC 311](https://opendata.dc.gov)
- [Oakland 311](https://data.oaklandca.gov/d/quth-gb8e)
- [Pittsburgh 311](https://data.wprdc.org/dataset/311-data)
- [Kansas City 311](https://data.kcmo.org/d/d4px-6rwg)
- [Baton Rouge 311](https://data.brla.gov/d/7ixm-mnvx)

## Load it

```python
import pandas as pd

df = pd.read_csv("https://raw.githubusercontent.com/winsparking/open-data/main/us-abandoned-car-response-times/abandoned-car-response-times.csv")
```

The same tables are on [Hugging Face](https://huggingface.co/datasets/winsparking/us-abandoned-car-response-times).

## License and citation

CC BY 4.0. Use it for anything, and link back to the page above.

Cite as: Park Graph, "How Long Until the City Deals With an Abandoned Car? 10 U.S. Cities," December 24, 2026, https://parkgraph.com/data/abandoned-car-response-times

Own a private lot with a car that will not move? See [how Park Graph lots work](https://parkgraph.com).
