# Do They Ticket on Christmas? U.S. Holiday Parking Tickets

How many parking tickets 8 U.S. cities write on 17 holidays, compared with a normal day, plus tickets by weekday and hour. Built from 41,951,937 officer-written tickets, 2023 through 2025, in each city's own public records. Published by [Park Graph](https://parkgraph.com). Data read December 22, 2026.

## Key findings

- **Christmas Day is the safest day to park, but not everywhere.** Los Angeles still writes 12% of a normal day's tickets. New York City writes 14%: 4,386 tickets on December 25, 2025.
- **Cambridge, Massachusetts wrote 0 tickets on Christmas** in all three years. Washington, DC wrote 18 in 2025.
- **Good Friday, Easter and Halloween are close to normal days** in most of the 8 cities. Washington wrote 102% of normal on Good Friday.
- **Black Friday splits the map.** New York City writes 154% of a normal Friday. Washington writes 5%.
- **Sunday is the lightest day of the week in all 8 cities,** from 0.2% of tickets in Cambridge to 7.1% in Baltimore. An even split would be 14.3%.

### Tickets as a share of a normal day, 2023–2025

| Holiday | New York City | Los Angeles | San Francisco | Washington | Baltimore | Buffalo | Cambridge | Syracuse |
|---|---|---|---|---|---|---|---|---|
| New Year's Day | 20% | 24% | 6% | 8% | 12% | 15% | <1% | 24% |
| Martin Luther King Jr. Day | 63% | 22% | 42% | 3% | 2% | 14% | <1% | 28% |
| Presidents' Day | 67% | 20% | 40% | 3% | 4% | 65% | 2% | 36% |
| Good Friday | 68% | 90% | 96% | 102% | 26% | 39% | 108% | 82% |
| Easter Sunday | 98% | 89% | 92% | 76% | 106% | 57% | 27% | 108% |
| Memorial Day | 22% | 25% | 45% | 5% | 11% | 30% | <1% | 8% |
| Juneteenth | 60% | 21% | 37% | 7% | 4% | 30% | <1% | 8% |
| Independence Day | 15% | 20% | 36% | 8% | 11% | 34% | <1% | 14% |
| Labor Day | 20% | 24% | 43% | 7% | 8% | 29% | <1% | 13% |
| Columbus Day / Indigenous Peoples' Day | 52% | 21% | 37% | 3% | 2% | 36% | <1% | 12% |
| Halloween | 85% | 76% | 80% | 88% | 92% | 92% | 79% | 118% |
| Veterans Day | 64% | 27% | 48% | 8% | 13% | 51% | 1% | 23% |
| Thanksgiving Day | 15% | 18% | 4% | <1% | 13% | 14% | <1% | 4% |
| Black Friday | 154% | 59% | 33% | 5% | 69% | 60% | 96% | 44% |
| Christmas Eve | 76% | 24% | 81% | 32% | 64% | 36% | 6% | 34% |
| Christmas Day | 14% | 12% | 3% | <1% | <1% | 2% | 0% | 1% |
| New Year's Eve | 57% | 55% | 82% | 58% | 105% | 66% | 66% | 72% |

100% means a normal day. Buffalo's New Year's Day uses 2024 and 2025 only.

## Files

| File | Rows | What it holds |
|---|---|---|
| holiday_summary.csv | 136 | One row per city and holiday: three-year total, normal total, percent of normal, lowest and highest year |
| holiday_dates.csv | 407 | One row per city and holiday date |
| daily_tickets.csv | 8,768 | Tickets per city per day, January 1, 2023 to December 31, 2025. Blank means the city's file has a gap |
| weekdays.csv | 56 | Tickets by day of the week |
| weekday_hours.csv | 1,176 | Tickets by weekday and hour, 7 cities. Buffalo publishes no times |

## Method

1. **Officer-written tickets only.** Speed camera, red light camera and bus lane camera tickets are left out, because cameras run every day. In Los Angeles, bus cameras began in late 2024. Their tickets carry the codes 22500M and 22500I, and both are left out from November 2024.
2. **A normal day** is the median of the same weekday in the 4 weeks before and after, skipping other holidays.
3. **Percent of normal** is three years of holiday tickets divided by three years of normal-day tickets.
4. Holidays are counted on the actual date, not the observed date.

## How we checked it

- New York City publishes tickets in fiscal-year files that overlap. We matched ticket numbers across files and removed 2,191,618 duplicates. A simple sum counts July 4, 2023 as 6,482 tickets. The true number is 3,245.
- We recounted all 51 holiday dates by unique ticket number in New York City, Los Angeles, San Francisco and Buffalo. Three cities matched exactly. New York City was within 1 ticket on every date. The Los Angeles match was made before its camera tickets were removed in version 2.
- Baltimore and Syracuse store local time labeled as UTC. We tested that against meter hours and corrected it.
- Near-zero days that are not on the holiday list match real events: DC Emancipation Day, Patriots' Day in Cambridge, and Baltimore's snow days on January 16, 2024 and January 6, 2025.

## Limits

- **Fewer tickets does not mean parking is legal.** Hydrants, red zones, crosswalks and disabled spaces are enforced every day. Read the sign.
- The count shows enforcement, not the rule. A city can suspend meters and still ticket for blocking a hydrant.
- Known gaps, left blank: Los Angeles October 16, 2024; San Francisco November 14–15, 2023; Buffalo January 1–7, 2023.
- Private lots set their own rules and are not included.

## Changes

- **Version 2, December 24, 2026:** corrected Los Angeles. Version 1 included 130,194 bus camera tickets from November 2024 through December 2025. The other seven cities did not change.

## Sources

- New York City: https://data.cityofnewyork.us/d/9mwx-gamw and earlier fiscal years 869v-vr48, 8zf9-spf8, m5vz-tzqv
- Los Angeles: https://data.lacity.org/d/4f5p-udkv
- San Francisco: https://data.sf.gov/d/ab4h-6ztd
- Washington, DC: https://opendata.dc.gov (Parking Violations, monthly files)
- Baltimore: https://data.baltimorecity.gov (Parking and Moving Citations)
- Buffalo: https://data.buffalony.gov/d/yvvn-sykd
- Cambridge: https://data.cambridgema.gov/d/vnxa-cuyr
- Syracuse: https://data.syr.gov (Parking Violations)

## Related datasets

- [U.S. parking ticket fines by city](https://huggingface.co/datasets/winsparking/us-parking-ticket-fines-by-city)
- [U.S. city parking meter rates](https://huggingface.co/datasets/winsparking/us-city-parking-meter-rates)
- [U.S. parking app fees](https://huggingface.co/datasets/winsparking/us-parking-app-fees)

## License and citation

CC BY 4.0. Cite as: Park Graph, "U.S. Holiday Parking Tickets," version 2, December 24, 2026, https://parkgraph.com/data, CC BY 4.0. Source records belong to each city.
