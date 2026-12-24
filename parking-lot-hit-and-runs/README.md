# Parking Lot Hit-and-Runs: How Often Drivers Leave, and When

What 8,883 police-reported parking lot crashes in Chicago and Denver say about hit-and-runs: how often the driver leaves, at what hour, and what gets hit. Full year 2025. Published by [Wins Parking](https://winsparking.com). Checked December 24, 2026.

Charts, full tables and answers: [winsparking.com/data/parking-lot-hit-and-runs](https://winsparking.com/data/parking-lot-hit-and-runs)

## Key findings

- **When a parked car is hit in a lot, the driver often leaves.** In Chicago it happened in 48% of 3,744 cases. In Denver it was 76% of 1,113.
- **Denver drivers left 65% of parking lot crashes,** against 34% on streets. In Chicago it was 34% in lots and 30% on streets.
- **Afternoon is the risky time.** 48% of parking lot crashes happened between noon and 6 PM. The peak hour was 1 PM.
- **A parked car was hit in 52% of Chicago parking lot crashes.** People on foot were hit in 173 cases, and 47% of those drivers left.
- **Lots and private property make up 15% of all reported crashes in Delaware,** one of the few states that counts them: 5,617 of 36,881 in 2025.

## Lots against streets

| City | Where | Crashes | Hit-and-runs | Share that left |
|---|---|---|---|---|
| Chicago, IL | Parking lots | 7,151 | 2,427 | 33.9% |
| Chicago, IL | Parking lots, a parked car was hit | 3,744 | 1,791 | 47.8% |
| Chicago, IL | Streets and all other places | 101,969 | 30,453 | 29.9% |
| Denver, CO | Parking lots | 1,732 | 1,124 | 64.9% |
| Denver, CO | Parking lots, a parked car was hit | 1,113 | 850 | 76.4% |
| Denver, CO | Streets and all other places | 15,851 | 5,368 | 33.9% |

## Files

| File | Rows | What it holds |
|---|---|---|
| [parking-lot-hit-and-runs.csv](parking-lot-hit-and-runs.csv) | 6 | Crashes and hit-and-runs in lots and on streets |
| [by-hour.csv](by-hour.csv) | 48 | By hour of day |
| [by-weekday.csv](by-weekday.csv) | 14 | By weekday |
| [by-month.csv](by-month.csv) | 24 | By month |
| [by-crash-type.csv](by-crash-type.csv) | 10 | By type of crash, Chicago |
| [by-year-chicago.csv](by-year-chicago.csv) | 8 | Chicago, 2018 to 2025 |
| [delaware-private-property.csv](delaware-private-property.csv) | 8 | Crashes on private property in Delaware, 2018 to 2025 |

### Columns

- `crashes`: Crashes in a police report
- `hit_and_runs`: Crashes where a driver left the scene
- `pct_hit_and_run`: Hit-and-runs as a share of crashes
- `hour`: Hour the crash happened, or the hour the owner gave if it was found later

## How we counted

Chicago crash reports record the type of roadway, and one type is parking lot. Denver crash reports have a parking lot code in the road description. We counted all 2025 reports with those codes, then compared them with every other crash in the same city. Delaware marks crashes on private property, which includes private lots, but it does not publish a hit-and-run field.

## Limits

Only crashes reported to police are counted, and many dents never are. In some places police do not take reports on private property. A driver who left may have been found later. Two cities are not the whole country. Denver reports with no road description or still under investigation are left out, and its file holds fewer reports than usual for January 2025.

## Sources

- [Traffic Crashes, City of Chicago](https://data.cityofchicago.org/d/85ca-t3if)
- [Traffic Accidents, City and County of Denver](https://opendata-geospatialdenver.hub.arcgis.com/datasets/db00bd99ea534d8987e0913a191ebe19)
- [Public Crash Data, State of Delaware](https://data.delaware.gov/d/827n-m6xc)

## Load it

```python
import pandas as pd

df = pd.read_csv("https://raw.githubusercontent.com/winsparking/open-data/main/parking-lot-hit-and-runs/parking-lot-hit-and-runs.csv")
```

The same tables are on [Hugging Face](https://huggingface.co/datasets/winsparking/parking-lot-hit-and-runs).

## License and citation

CC BY 4.0. Use it for anything, and link back to the page above.

Cite as: Wins Parking, "Parking Lot Hit-and-Runs: How Often Drivers Leave, and When," December 24, 2026, https://winsparking.com/data/parking-lot-hit-and-runs

Cameras, lighting and layout cut these crashes. See [parking lot design, build and management](https://winsparking.com/design-build).
