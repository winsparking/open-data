# Where Is America Building? Housing Permits by County

New homes permitted in every U.S. county that reports, January through November 2026, next to the same months of 2025. Published by [JOLT Rents](https://joltrents.com). Checked December 24, 2026.

Charts, full tables and answers: [joltrents.com/data/building-permits-by-county/](https://joltrents.com/data/building-permits-by-county/)

## Key findings

- **Los Angeles County, California leads the country** with 27,203 new homes permitted, up 38% from a year earlier. Maricopa County, Arizona is second with 23,054 and Harris County, Texas third with 22,575.
- **The whole country is down 1.9%:** 1,283,852 homes in 11 months, against 1,308,818 a year earlier.
- **Texas permitted the most of any state,** 175,550 homes. Florida permitted 147,489 and California 99,417.
- **For its size, Brunswick County, North Carolina is the busiest** county with 100,000 or more people: 29 new homes for every 1,000 residents.
- **Biggest jump among large builders:** Queens County, New York, up 122%. **Biggest drop:** Tippecanoe County, Indiana, down 65%.

## The 25 busiest counties

| County | New homes | Single-family | In buildings of 5+ units | Change from a year earlier | Per 1,000 people |
|---|---|---|---|---|---|
| Los Angeles County, California | 27,203 | 9,256 | 16,562 | +38% | 2.81 |
| Maricopa County, Arizona | 23,054 | 13,114 | 9,309 | -14% | 4.92 |
| Harris County, Texas | 22,575 | 14,300 | 6,401 | -20% | 4.47 |
| Tarrant County, Texas | 14,399 | 7,545 | 6,631 | +11% | 6.4 |
| Wake County, North Carolina | 13,636 | 7,468 | 6,017 | +9% | 10.85 |
| Collin County, Texas | 13,061 | 8,873 | 4,089 | -30% | 10.07 |
| Travis County, Texas | 12,248 | 5,076 | 6,813 | -9% | 8.81 |
| Dallas County, Texas | 11,785 | 4,481 | 6,967 | +15% | 4.43 |
| Miami-Dade County, Florida | 11,055 | 2,006 | 8,664 | -14% | 3.95 |
| Montgomery County, Texas | 10,399 | 9,927 | 385 | -20% | 13.31 |
| Lee County, Florida | 9,812 | 7,005 | 2,613 | -23% | 11.21 |
| King County, Washington | 9,620 | 2,208 | 6,661 | +36% | 4.1 |
| San Diego County, California | 9,311 | 2,915 | 5,246 | -12% | 2.84 |
| Fort Bend County, Texas | 9,125 | 7,832 | 1,233 | -19% | 9.36 |
| Fulton County, Georgia | 8,915 | 1,827 | 6,819 | +4% | 8.11 |
| Denton County, Texas | 8,856 | 6,028 | 2,433 | -0% | 8.28 |
| Bronx County, New York | 8,732 | 7 | 8,630 | +108% | 6.21 |
| Kings County, New York | 8,680 | 21 | 8,490 | +76% | 3.27 |
| Pasco County, Florida | 8,302 | 5,723 | 2,556 | +9% | 12.31 |
| Hillsborough County, Florida | 8,188 | 3,592 | 4,559 | -3% | 5.2 |
| Franklin County, Ohio | 7,992 | 1,644 | 6,265 | -20% | 5.87 |
| Clark County, Nevada | 7,742 | 5,985 | 1,739 | -42% | 3.22 |
| Manatee County, Florida | 7,013 | 5,385 | 1,530 | -31% | 14.98 |
| Queens County, New York | 6,954 | 54 | 6,574 | +122% | 2.95 |
| Palm Beach County, Florida | 6,842 | 3,250 | 3,446 | +70% | 4.34 |

## Files

| File | Rows | What it holds |
|---|---|---|
| [building-permits-by-county.csv](building-permits-by-county.csv) | 3,020 | One row per county |
| [building-permits-by-state.csv](building-permits-by-state.csv) | 51 | State totals |

### Columns

- `homes_permitted`: New housing units authorized by permits, January to November 2026
- `single_family`: Units in one-unit buildings
- `units_in_2_to_4_unit_buildings / units_in_5_plus_unit_buildings`: Units in small and large apartment buildings
- `construction_value_usd`: Construction value stated on the permits, land not included
- `homes_permitted_same_months_2025`: January to November 2025
- `homes_permitted_2025_full_year`: All of 2025
- `change_pct`: Change from the same months of 2025
- `homes_per_1000_people`: Units per 1,000 residents, July 2025 population

## How we counted

We read the county files of the Building Permits Survey from the U.S. Census Bureau: year to date for November 2026 and November 2025, and the 2025 annual file. Units are housing units, so a 200-unit building counts as 200. "Biggest jump" and "biggest drop" cover counties with at least 2,000 homes permitted in the earlier period.

## Limits

A permit is not a finished home. The 2026 figures are preliminary, and the Census Bureau fills in places that report late. Counties with no permit office are missing. Commercial buildings are not in this survey.

## Sources

- [Building Permits Survey, U.S. Census Bureau](https://www.census.gov/construction/bps/)
- [County population estimates, 2025, U.S. Census Bureau](https://www.census.gov/programs-surveys/popest.html)

## Load it

```python
import pandas as pd

df = pd.read_csv("https://raw.githubusercontent.com/winsparking/open-data/main/us-building-permits-by-county/building-permits-by-county.csv")
```

The same tables are on [Hugging Face](https://huggingface.co/datasets/winsparking/us-building-permits-by-county).

## License and citation

CC BY 4.0. The Census figures are U.S. public domain.

Cite as: JOLT Rents, "Where Is America Building? Housing Permits by County," December 24, 2026, https://joltrents.com/data/building-permits-by-county/

Building in one of these counties? See [mobile offices and storage containers delivered to the jobsite](https://joltrents.com).
