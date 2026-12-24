# When Does Construction Site Theft Happen? 9 U.S. Cities

2,610 thefts and break-ins that police recorded at construction sites in nine cities during 2025, by hour, weekday and month. Published by [JOLT Rents](https://joltrents.com). Checked December 24, 2026.

Charts, full tables and answers: [joltrents.com/data/construction-site-theft/](https://joltrents.com/data/construction-site-theft/)

## Key findings

- **Thefts cluster at quitting time.** The most common start is 5 PM, and 35% begin between 3 PM and 7 PM. Many are found the next morning, so police log the time the crew last saw the property.
- **39% start between 6 PM and 6 AM.** 20% start on a weekend.
- **Friday is the most common day** and May the most common month.
- **Charlotte has the highest rate:** 77.3 jobsite thefts for every 100,000 residents. Chicago has the lowest at 3.7.
- **36% were break-ins** to a building or trailer. The rest were tools, material, equipment, vehicles, or things taken from vehicles.
- **Losses can be large.** In Dallas, 78 of 292 jobsite thefts (27%) were charged at $30,000 or more.

## The nine cities

| City | Jobsite thefts | Per 100,000 people | Break-ins | 6 PM to 6 AM | Weekend | Peak month |
|---|---|---|---|---|---|---|
| Charlotte, NC | 746 | 77.3 | 287 | Not published | 16% | May |
| Dallas, TX | 373 | 28.1 | 55 | 41% | 19% | May |
| New York, NY | 358 | 4.2 | 273 | 47% | 24% | August |
| Austin, TX | 332 | 33.1 | 160 | 44% | 26% | August |
| Nashville, TN | 238 | 33.0 | 16 | 35% | 23% | February |
| Atlanta, GA | 208 | 39.3 | 41 | 34% | 21% | October |
| Phoenix, AZ | 187 | 11.2 | 44 | 31% | 19% | March |
| Chicago, IL | 102 | 3.7 | 42 | 32% | 19% | October |
| Baltimore, MD | 66 | 11.6 | 25 | 36% | 12% | November |

## Files

| File | Rows | What it holds |
|---|---|---|
| [jobsite-theft-by-city.csv](jobsite-theft-by-city.csv) | 9 | One row per city |
| [jobsite-theft-by-hour.csv](jobsite-theft-by-hour.csv) | 192 | Counts by hour of day |
| [jobsite-theft-by-weekday.csv](jobsite-theft-by-weekday.csv) | 63 | Counts by weekday |
| [jobsite-theft-by-month.csv](jobsite-theft-by-month.csv) | 108 | Counts by month |

### Columns

- `jobsite_thefts`: Thefts and break-ins with the location coded as a construction site or construction trailer
- `break_ins`: Burglaries of a building, shed or trailer on the site
- `thefts`: Property taken without a break-in
- `thefts_from_vehicles / stolen_vehicles`: Property taken from a vehicle on site, and vehicles taken from the site
- `per_100k_people`: Per 100,000 residents, July 2025
- `pct_6pm_to_6am / pct_weekend`: Share that started in those hours or on Saturday or Sunday
- `hour`: Hour the incident began, local time

## How we counted

Each city publishes its police incidents with a code for the kind of place. We kept 2025 incidents coded as a construction site, then kept thefts, burglaries and vehicle thefts. One incident counts once, even with several charges. Vandalism, trespass, assault, fraud and lost property are left out. Hour figures leave out Charlotte, which publishes dates only, and records in Austin and Phoenix stamped exactly midnight, which often means the time is unknown.

## Limits

Many thefts are never reported. Officers do not always pick the construction-site code, and they may use the street address type instead, so compare the timing first and the city totals second. Start times are often the last time someone saw the property.

## Changes

- **Version 2, December 24, 2026:** corrected Phoenix. Version 1 left out most Phoenix records after mid-September 2025, because the city changed its date format. Phoenix went from 136 to 187. The other eight cities did not change.

## Sources

- [New York City](https://data.cityofnewyork.us/d/qgea-i56i)
- [Chicago](https://data.cityofchicago.org/d/ijzp-q8t2)
- [Dallas](https://www.dallasopendata.com/d/qv6i-rri7)
- [Austin](https://datahub.austintexas.gov/d/fdj4-gpfu)
- [Charlotte-Mecklenburg](https://data.charlottenc.gov)
- [Atlanta](https://opendata.atlantapd.org)
- [Baltimore](https://data.baltimorecity.gov)
- [Nashville](https://data.nashville.gov)
- [Phoenix](https://www.phoenixopendata.com/dataset/crime-data)

## Load it

```python
import pandas as pd

df = pd.read_csv("https://raw.githubusercontent.com/winsparking/open-data/main/us-construction-site-theft-by-city/jobsite-theft-by-city.csv")
```

The same tables are on [Hugging Face](https://huggingface.co/datasets/winsparking/us-construction-site-theft-by-city).

## License and citation

CC BY 4.0. Use it for anything, and link back to the page above.

Cite as: JOLT Rents, "When Does Construction Site Theft Happen? 9 U.S. Cities," December 24, 2026, https://joltrents.com/data/construction-site-theft/

Lock tools and material in steel. See [jobsite storage containers and mobile offices](https://joltrents.com).
