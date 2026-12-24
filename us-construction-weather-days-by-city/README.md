# How Many Rain Days Should a Construction Schedule Allow? 816 U.S. Cities

Normal rain, freeze and heat days for each month in 816 U.S. cities with 50,000 or more people. Use it to set weather days in a schedule or back up a delay claim. Published by [JOLT Rents](https://joltrents.com). Checked December 24, 2026.

Charts, full tables and answers: [joltrents.com/data/construction-weather-days/](https://joltrents.com/data/construction-weather-days/)

## Key findings

- **Seattle is the wettest big city for a crew.** It gets 94 days a year with a tenth of an inch of rain or more, or about 68 weekdays.
- **Las Vegas is the driest,** with 11 rain days, about 8 of them on weekdays.
- **The month matters more than the city.** Seattle averages 12 rain days in November and 2.1 in July.
- **Cold adds to it up north.** In Chicago the temperature stays at or below freezing on 39 days a year. In Denver it is 21.
- **Heat adds to it in the desert.** Mesa averages 112 days at 100 °F or hotter. Houston averages 100 days at 90 °F or hotter.

## The 20 largest cities

| City | Rain days | Rain weekdays | Half inch or more | Below freezing all day | 90 °F or hotter | 100 °F or hotter | Wettest month |
|---|---|---|---|---|---|---|---|
| New York, NY | 75.2 | 53.7 | 30.9 | 14.3 | 21.6 | 0.8 | Dec |
| Los Angeles, CA | 21.2 | 15.1 | 8.4 | 0.0 | 4.7 | 0.2 | Feb |
| Chicago, IL | 76.5 | 54.6 | 26.5 | 39.3 | 20.9 | 0.5 | May |
| Houston, TX | 65.8 | 47.0 | 32.2 | 0.0 | 100.5 | 2.8 | Jun |
| Phoenix, AZ | 17.2 | 12.3 | 4.1 | 0.0 | 173.4 | 111.3 | Aug |
| Philadelphia, PA | 73.3 | 52.4 | 29.5 | 13.1 | 29.6 | 0.6 | Mar |
| San Antonio, TX | 45.6 | 32.6 | 19.2 | 0.2 | 122.4 | 17.8 | May |
| San Diego, CA | 19.9 | 14.2 | 5.8 | 0.0 | 16.1 | 1.2 | Feb |
| Dallas, TX | 52.3 | 37.4 | 24.7 | 1.3 | 107.6 | 22.3 | May |
| Fort Worth, TX | 49.5 | 35.4 | 23.2 | 1.8 | 105.6 | 24.1 | May |
| Jacksonville, FL | 76.3 | 54.5 | 33.3 | 0.0 | 80.1 | 0.7 | Aug |
| Austin, TX | 49.7 | 35.5 | 22.1 | 0.5 | 122.9 | 28.8 | May |
| San Jose, CA | 38.4 | 27.4 | 11.2 | 0.0 | 20.9 | 2.3 | Feb |
| Charlotte, NC | 72.8 | 52.0 | 30.0 | 1.1 | 49.3 | 1.0 | Mar |
| Columbus, OH | 81.9 | 58.5 | 27.9 | 27.6 | 20.7 | 0.1 | May |
| Indianapolis, IN | 77.7 | 55.5 | 29.6 | 29.1 | 19.9 | 0.4 | May |
| Seattle, WA | 94.5 | 67.5 | 21.0 | 0.8 | 2.1 | 0.1 | Nov |
| Denver, CO | 37.5 | 26.8 | 7.1 | 20.6 | 42.1 | 1.5 | May |
| Nashville, TN | 80.7 | 57.6 | 34.2 | 6.2 | 54.2 | 1.1 | Mar |
| Oklahoma City, OK | 52.5 | 37.5 | 24.0 | 7.3 | 73.5 | 12.6 | May |

## Files

| File | Rows | What it holds |
|---|---|---|
| [construction-weather-days-by-city.csv](construction-weather-days-by-city.csv) | 816 | One row per city, full-year totals |
| [construction-weather-days-by-month.csv](construction-weather-days-by-month.csv) | 9,792 | One row per city and month |

### Columns

- `rain_days`: Average days a year with 0.10 inch of rain or melted snow, or more
- `rain_workdays`: Rain days times 5/7, the share that lands on Monday to Friday
- `heavy_rain_days`: Days with 0.50 inch or more
- `any_rain_days`: Days with any measured rain (0.01 inch or more)
- `freezing_all_day`: Days when the high stays at or below 32 °F
- `days_90f / days_100f`: Days with a high of at least 90 °F or 100 °F
- `wettest_month / driest_month`: Months with the most and fewest rain days
- `station, station_miles, station_elevation_diff_ft`: The weather station used and how well it fits the city
- `record`: Complete, partly provisional or provisional, as rated by NOAA

## How we counted

We took the 1991 to 2020 climate normals from NOAA. Each city uses one station within 25 miles and 500 feet of elevation that reports both rain and temperature. We picked the closest, and leaned toward the city airport, a complete 30-year record and a similar elevation. A tenth of an inch is a common point where earthwork, roofing and paving stop. Your contract may set its own number, so the file has three rain levels.

## Limits

Rain, freeze and heat days can fall on the same date, so do not add them together. Normals are 30-year averages. Mud days after a storm are not counted. High wind is not in the monthly normals.

## Sources

- [NOAA U.S. Climate Normals, 1991 to 2020](https://www.ncei.noaa.gov/products/land-based-station/us-climate-normals)
- [U.S. Census Bureau city population estimates, 2025](https://www.census.gov/programs-surveys/popest.html)

## Load it

```python
import pandas as pd

df = pd.read_csv("https://raw.githubusercontent.com/winsparking/open-data/main/us-construction-weather-days-by-city/construction-weather-days-by-city.csv")
```

The same tables are on [Hugging Face](https://huggingface.co/datasets/winsparking/us-construction-weather-days-by-city).

## License and citation

CC BY 4.0. The NOAA and Census figures are U.S. public domain.

Cite as: JOLT Rents, "How Many Rain Days Should a Construction Schedule Allow? 816 U.S. Cities," December 24, 2026, https://joltrents.com/data/construction-weather-days/

Need a dry place to run the job? See [mobile offices and jobsite containers](https://joltrents.com).
