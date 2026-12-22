# U.S. Concrete Pouring Calendar

When it is warm enough to pour concrete without cold-weather protection, for 819 U.S. cities, all 50 states and 5,875 NOAA weather stations. Season start and end dates, best months, and the average number of cold, hot, rain and snow days in every month. Published by [JOLT Rents](https://joltrents.com).

## Key findings

- **223 of 819 cities have no normal cold season for concrete.** Their normal daily low never drops under 40°F.
- **Anchorage has the shortest season** of any city over 50,000 people: 101 days, June 2 to September 10. In the lower 48 it is Flagstaff at 106 days.
- **Denver gets 151 days,** May 7 to October 4. Chicago gets 205. New York gets 237.
- **Heat takes the place of cold in the Sun Belt.** Phoenix averages 159 days a year at 90°F or hotter. Its best month to pour is March.

| City | Cold-free season | Days | Best months | Hardest month |
|---|---|---|---|---|
| New York, NY | March 31 to November 22 | 237 | May, September, October | January |
| Los Angeles, CA | Year-round | 365 | May, June, July | October |
| Chicago, IL | April 12 to November 2 | 205 | May, August, September | January |
| Houston, TX | Year-round | 365 | March, April, November | July |
| Phoenix, AZ | Year-round | 365 | February, March, November | July |
| Dallas, TX | February 6 to December 13 | 311 | March, April, October | July |
| Denver, CO | May 7 to October 4 | 151 | May, June, September | January |
| Seattle, WA | March 23 to November 20 | 243 | June, July, September | December |
| Boston, MA | April 14 to November 8 | 209 | May, June, September | January |
| Atlanta, GA | March 3 to November 17 | 260 | April, May, October | January |
| Minneapolis, MN | April 25 to October 17 | 176 | June, August, September | December |
| Anchorage, AK | June 2 to September 10 | 101 | June, July, August | December |

## Files

| File | Rows | What it holds |
|---|---|---|
| cities.csv | 819 | Every U.S. city with 50,000 or more people and a complete NOAA station within 25 miles |
| city_months.csv | 9,828 | Month by month: normal temperatures, cold, hot, rain and snow days |
| states.csv | 50 | Median across all stations in the state |
| stations.csv | 5,875 | Every NOAA station with complete normals |

## Definitions

- **Cold-free season:** the longest run of days around midsummer when the normal daily low is 40°F or higher. ACI 306R, the industry guide to cold-weather concreting, sets its cold-weather threshold at 40°F.
- **Problem days:** average days in the month with a low at or below 40°F, plus days with a high at or above 90°F, plus days with 0.50 inch of rain or more. One day can count in two groups, so read it as a ranking score, not a count of lost days.
- **Best month:** the month with the fewest problem days.
- **Year-round:** the normal low never drops under 40°F. Single cold nights still happen. `days_low_40f_or_below` counts them.

## How we checked it

- All 12 monthly day counts were added up and compared with the annual values NOAA publishes, across 7 measures. No station differed by more than 0.75 day.
- For 8 major stations we rebuilt the counts from 30 years of raw daily readings (1991 to 2020). Chicago Midway: 158.9 cold days from raw data, 158.6 here. Phoenix Sky Harbor: 173.4 hot days, 173.4 here. The largest gap was 0.7 day a year.

## Limits

- These are 1991–2020 averages, not a forecast. Check the forecast for the pour date.
- The nearest station can sit at a different elevation from the jobsite. Station name, distance and elevation are in the file.
- State figures are the middle station, not weighted by area or population.
- Blank snow values mean the station does not publish snow normals.
- This is planning data. The project engineer and the specification decide when and how to pour.

## Sources

- NOAA U.S. Climate Normals 1991–2020, daily, monthly and annual: https://www.ncei.noaa.gov/products/land-based-station/us-climate-normals
- NOAA Global Historical Climatology Network daily: https://www.ncei.noaa.gov/products/land-based-station/global-historical-climatology-network-daily
- U.S. Census Bureau city populations, Vintage 2025, and place coordinates: https://www.census.gov/programs-surveys/popest.html

## Related datasets

- [Shipping container permit atlas](https://huggingface.co/datasets/winsparking/shipping-container-permit-atlas)
- [U.S. jobsite demand index](https://huggingface.co/datasets/winsparking/us-jobsite-demand-index)
- [U.S. data center construction projects](https://huggingface.co/datasets/winsparking/us-data-center-construction-projects)

## License and citation

CC BY 4.0. Cite as: JOLT Rents, "U.S. Concrete Pouring Calendar," version 1, https://joltrents.com/data/concrete-pouring-calendar, CC BY 4.0.
