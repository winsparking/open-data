# How Many Days a Year Does It Snow Enough to Plow? 813 U.S. Cities

The average number of days a year with enough new snow to trigger a plow visit, at 1, 2, 3 and 5 inches, for 813 U.S. cities with 50,000 or more people. Use it to price a per-push contract or check a seasonal bid. Published by [Wins Parking](https://winsparking.com). Checked December 24, 2026.

Charts, full tables and answers: [winsparking.com/data/snow-plow-days-by-city](https://winsparking.com/data/snow-plow-days-by-city)

## Key findings

- **Syracuse, New York leads.** It gets 2 or more inches of new snow on 20.5 days in a normal year. Rochester gets 16.1 and Buffalo 14.7.
- **Your trigger changes the bill.** In Denver, a contract that starts at 1 inch means about 16 plow days a year. One that starts at 2 inches means 8.5, and at 3 inches 4.7.
- **Chicago** averages 5.9 days at 2 inches, **Milwaukee** 8.0, **Boston** 7.0 and **New York** 4.5.
- **358 of the 813 cities** get at least one 2-inch day in a normal year. 293 get no 1-inch days at all.
- These are days with new snow, not storms. One long storm can count as two or three days.

## The 25 snowiest cities for plowing

| City | Days with 1+ in | Days with 2+ in | Days with 3+ in | Days with 5+ in | Snow in a normal year (in) |
|---|---|---|---|---|---|
| Syracuse, NY | 34.1 | 20.5 | 13.8 | 6.1 | 127.8 |
| Bozeman, MT | 28.6 | 17.5 | 10.4 | 4.2 | 91.3 |
| Erie, PA | 28.2 | 16.9 | 11.0 | 5.3 | 104.3 |
| Rochester, NY | 29.2 | 16.1 | 9.9 | 3.9 | 102.0 |
| Boulder, CO | 22.0 | 15.7 | 11.5 | 5.9 | 92.8 |
| Buffalo, NY | 25.6 | 14.7 | 9.1 | 4.4 | 95.4 |
| Herriman, UT | 18.9 | 14.7 | 10.9 | 5.6 | 81.9 |
| Sandy, UT | 18.9 | 14.7 | 10.9 | 5.6 | 81.9 |
| South Jordan, UT | 18.9 | 14.7 | 10.9 | 5.6 | 81.9 |
| West Jordan, UT | 18.9 | 14.7 | 10.9 | 5.6 | 81.9 |
| Duluth, MN | 24.8 | 13.8 | 8.7 | 4.2 | 90.2 |
| Flagstaff, AZ | 18.7 | 13.8 | 10.8 | 6.3 | 90.1 |
| Grand Rapids, MI | 23.5 | 13.5 | 8.1 | 3.0 | 77.6 |
| Kentwood, MI | 23.5 | 13.5 | 8.1 | 3.0 | 77.6 |
| Wyoming, MI | 23.5 | 13.5 | 8.1 | 3.0 | 77.6 |
| Arvada, CO | 21.4 | 13.3 | 8.3 | 3.2 | 75.5 |
| Battle Creek, MI | 21.7 | 13.1 | 7.1 | 1.9 | 64.6 |
| Kalamazoo, MI | 21.7 | 13.1 | 7.1 | 1.9 | 64.6 |
| Casper, WY | 22.2 | 12.8 | 7.4 | 2.7 | 71.8 |
| Castle Rock, CO | 17.0 | 11.4 | 6.7 | 2.1 | 57.5 |
| Lakewood, CO | 16.7 | 11.3 | 7.0 | 2.9 | 58.0 |
| Great Falls, MT | 20.3 | 11.0 | 6.1 | 2.5 | 66.1 |
| Youngstown, OH | 22.1 | 10.9 | 6.1 | 1.9 | 67.8 |
| Cleveland, OH | 19.5 | 10.9 | 6.3 | 2.5 | 63.8 |
| Parma, OH | 19.5 | 10.9 | 6.3 | 2.5 | 63.8 |

## Files

| File | Rows | What it holds |
|---|---|---|
| [snow-plow-days-by-city.csv](snow-plow-days-by-city.csv) | 813 | One row per city, with days at each trigger depth |
| [snow-plow-days-by-month.csv](snow-plow-days-by-month.csv) | 9,756 | The same counts for each month |

### Columns

- `rank_2in`: Rank by days with 2 or more inches of new snow
- `snow_days_1in, _2in, _3in, _5in`: Average days a year with at least that much new snow
- `snowfall_in`: Snow in a normal year, in inches
- `busiest_month / season_months`: Month with the most 1-inch days, and the first and last month that average at least half a day
- `freezing_nights`: Nights at or below 32 °F, a guide to salting
- `station, station_miles, station_elevation_diff_ft`: The weather station used, how far it is from the city center, and how much higher or lower it sits
- `record`: Complete, partly provisional or provisional, as rated by NOAA

## How we counted

We took the 1991 to 2020 climate normals from NOAA for every U.S. station that measures snow. Each city uses one station within 25 miles and 500 feet of elevation. We picked the closest, and leaned toward the city airport, a complete 30-year record and a similar elevation. City populations are July 2025 Census estimates.

## Limits

Normals are 30-year averages, so any one winter can be far above or below. Snow in a parking lot can differ from snow at the station. Drifting, ice and refreeze visits are not counted. Cities with no snow station in range are left out.

## Sources

- [NOAA U.S. Climate Normals, 1991 to 2020](https://www.ncei.noaa.gov/products/land-based-station/us-climate-normals)
- [U.S. Census Bureau city population estimates, 2025](https://www.census.gov/programs-surveys/popest.html)

## Load it

```python
import pandas as pd

df = pd.read_csv("https://raw.githubusercontent.com/winsparking/open-data/main/us-snow-plow-days-by-city/snow-plow-days-by-city.csv")
```

The same tables are on [Hugging Face](https://huggingface.co/datasets/winsparking/us-snow-plow-days-by-city).

## License and citation

CC BY 4.0. The NOAA and Census figures are U.S. public domain.

Cite as: Wins Parking, "How Many Days a Year Does It Snow Enough to Plow? 813 U.S. Cities," December 24, 2026, https://winsparking.com/data/snow-plow-days-by-city

Need a lot plowed or managed all winter? See [parking lot design, build and management](https://winsparking.com).
