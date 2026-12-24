# The Most Ticketed Streets in 7 U.S. Cities

The 25 streets that got the most parking tickets in each of seven cities in 2025, and the 25 worst blocks in six of them. Based on 12.7 million tickets. Published by [Park Graph](https://parkgraph.com). Version 3, checked December 24, 2026.

Charts, full tables and answers: [parkgraph.com/data/most-ticketed-streets](https://parkgraph.com/data/most-ticketed-streets)

## Key findings

- **Broadway in Manhattan is the most ticketed street** in the study: 143,907 tickets in 2025, or 394 a day. 3rd Ave is second in New York with 103,606.
- **In Los Angeles it is Ventura Blvd,** with 24,005. **In San Francisco it is Mission St,** with 37,406.
- **In Baltimore it is Charles St** with 12,328, and in Cambridge Massachusetts Ave with 29,658. That is more than 1 in 10 of all tickets in Cambridge.
- **The worst single block outside New York is in Cambridge.** The first block of Brattle St got 8,239 tickets, 23 a day.
- **The worst block in San Francisco** is the first block of Drumm St, next to the ferry terminal, with 7,990.

## Top street in each city

| City | Most ticketed street | Tickets in 2025 | Tickets a day | All tickets in the city |
|---|---|---|---|---|
| New York, NY | Broadway | 143,907 | 394 | 8,768,401 |
| Los Angeles, CA | Ventura Blvd | 24,005 | 66 | 1,904,678 |
| San Francisco, CA | Mission St | 37,406 | 102 | 1,358,017 |
| Baltimore, MD | Charles St | 12,328 | 34 | 304,497 |
| Cambridge, MA | Massachusetts Ave | 29,658 | 81 | 282,478 |
| Syracuse, NY | Walnut Pl | 3,170 | 9 | 62,058 |
| Everett, WA | Colby Ave | 1,726 | 5 | 12,524 |

## Top 10 in New York City

| Rank | Street | Borough | Tickets |
|---|---|---|---|
| 1 | Broadway | Manhattan | 143,907 |
| 2 | 3rd Ave | Manhattan | 103,606 |
| 3 | Madison Ave | Manhattan | 87,351 |
| 4 | Lexington Ave | Manhattan | 70,980 |
| 5 | 5th Ave | Manhattan | 66,481 |
| 6 | 2nd Ave | Manhattan | 64,003 |
| 7 | 1st Ave | Manhattan | 60,802 |
| 8 | Amsterdam Ave | Manhattan | 49,177 |
| 9 | 6th Ave | Manhattan | 47,727 |
| 10 | Queens Blvd | Queens | 45,157 |

## Files

| File | Rows | What it holds |
|---|---|---|
| [most-ticketed-streets.csv](most-ticketed-streets.csv) | 175 | Top 25 streets in each city |
| [most-ticketed-blocks.csv](most-ticketed-blocks.csv) | 150 | Top 25 blocks in each city except New York |
| [city-totals.csv](city-totals.csv) | 7 | Tickets in each city and its top street |

### Columns

- `street`: Street name, with common abbreviations made the same
- `borough`: New York only, because the same street name can exist in several boroughs
- `block`: Hundred block, or a city lot. A first block covers numbers 1 to 99
- `tickets`: Parking tickets with a 2025 issue date
- `pct_of_city_tickets`: Share of every parking ticket in that city
- `tickets_per_day`: Tickets divided by 365

## How we counted

We counted every 2025 parking ticket in the open data of seven cities and grouped them by street. Speed, red light and bus-lane camera tickets are left out where the city marks them. We made spellings match, such as Avenue and Ave, and put directions in front of the name. In New York each street is counted within one borough. New York publishes tickets by fiscal year, so its 2025 count joins two files: fiscal year 2025 for January to June and fiscal year 2026 for July to December.

## Limits

Long streets collect more tickets than short ones, so use the block list to compare places of the same size. Some tickets have no usable address. They are left out of the street lists but stay in the city totals. In Syracuse that includes tickets written in city lots and parks. New York block counts are not included because many tickets there have no house number.

## Changes

- **Version 3, December 24, 2026:** corrected Syracuse. Earlier versions read only about half of the city's records. The other six cities did not change.
- **Version 2, December 24, 2026:** corrected New York. Version 1 counted only January to June 2025 there and linked to the wrong city file. The other six cities did not change.

## Sources

- [New York City, fiscal year 2025](https://data.cityofnewyork.us/d/m5vz-tzqv)
- [New York City, fiscal year 2026](https://data.cityofnewyork.us/d/9mwx-gamw)
- [Los Angeles](https://data.lacity.org/d/4f5p-udkv)
- [San Francisco](https://data.sf.gov/d/ab4h-6ztd)
- [Baltimore](https://data.baltimorecity.gov)
- [Cambridge](https://data.cambridgema.gov/d/vnxa-cuyr)
- [Syracuse](https://data.syr.gov)
- [Everett](https://data.everettwa.gov/d/j78y-rzpy)

## Load it

```python
import pandas as pd

df = pd.read_csv("https://raw.githubusercontent.com/winsparking/open-data/main/most-ticketed-streets-by-city/most-ticketed-streets.csv")
```

The same tables are on [Hugging Face](https://huggingface.co/datasets/winsparking/most-ticketed-streets-by-city).

## License and citation

CC BY 4.0. Use it for anything, and link back to the page above.

Cite as: Park Graph, "The Most Ticketed Streets in 7 U.S. Cities," December 24, 2026, https://parkgraph.com/data/most-ticketed-streets

Find a legal space first: [parking near you on Park Graph](https://parkgraph.com).
