# U.S. Pothole Clock

How many days 16 U.S. cities take to close a pothole report. 145,937 reports opened in 2025, read from each city's own public records. Published by [Wins Parking](https://winsparking.com). Status checked December 22, 2026.

## Key findings

- **Fastest:** Austin, Baltimore and New York City closed the median report in 1 day.
- **Slowest:** Oakland's median was 350 days. New Orleans was 29. Pittsburgh was 26.
- **Closed within a week:** Washington, DC closed 99.4% of reports in 7 days. Chicago closed 47.2%. Oakland closed 8.4%.
- **Most reports per person:** Cincinnati, 286.3 per 10,000 residents.

| Rank | City | Reports counted | Median days to close | Closed within 7 days | Closed within 30 days |
|---|---|---|---|---|---|
| 1 | Austin, TX | 2,935 | 1 | 98.6% | 99.7% |
| 2 | Baltimore, MD | 7,540 | 1 | 98.5% | 99.9% |
| 3 | New York City, NY | 40,113 | 1 | 90.2% | 91.9% |
| 4 | Washington, DC | 4,357 | 2 | 99.4% | 100.0% |
| 5 | Seattle, WA | 6,336 | 2 | 98.5% | 100.0% |
| 6 | Dallas, TX | 8,069 | 2 | 96.9% | 99.8% |
| 7 | Cincinnati, OH | 8,999 | 3 | 78.9% | 99.7% |
| 8 | Baton Rouge, LA | 3,531 | 4 | 70.7% | 93.1% |
| 9 | Boston, MA | 10,707 | 4 | 58.0% | 61.6% |
| 10 | Cambridge, MA | 816 | 5 | 66.5% | 90.9% |
| 11 | Chicago, IL | 33,861 | 9 | 47.2% | 71.6% |
| 12 | Cleveland, OH | 2,475 | 13 | 38.0% | 72.8% |
| 13 | Kansas City, MO | 6,768 | 13 | 35.8% | 77.6% |
| 14 | Pittsburgh, PA | 5,105 | 26 | 24.5% | 52.6% |
| 15 | New Orleans, LA | 1,939 | 29 | 36.2% | 51.3% |
| 16 | Oakland, CA | 2,386 | 350 | 8.4% | 21.4% |

## Files

| File | Rows | What it holds |
|---|---|---|
| cities.csv | 16 | One row per city: counts, exclusions, median, 75th and 90th percentile, share closed in 1, 7 and 30 days, source link |
| city_months.csv | 192 | The same measures by month the report was opened |
| reports.csv.gz | 145,937 | One row per report: city, date opened, date closed, days. No addresses or names |

## Method

1. Every pothole report opened January 1 to December 31, 2025 in the city's open data system.
2. Left out: reports the city marked as duplicates, cancelled, or sent to another agency. The count of each is in cities.csv.
3. Days to close = date closed minus date opened, in calendar days. Same day is 0.
4. Reports never closed stay in the count. The median includes them, so a city cannot look fast by leaving hard ones open. A blank percentile means that share was never reached.

## How we checked it

- Kansas City publishes its own days-to-close figure. We compared 6,753 reports: 0 differences.
- New York City DOT keeps a separate file of pothole work orders. 16,173 closed orders from 2025 give the same median: 1 day.
- Chicago keeps a separate file of potholes patched. Its completed 2025 orders have a median of 6 days. Ours is 9 because it also counts requests that were not patched.
- City medians were recomputed from the published report file. All 16 match.
- Time stamps were tested for time zone errors. New Orleans, Cleveland and Baltimore label some local times as UTC. Those were corrected.

## Limits

- **Closed does not always mean filled.** Cities also close a report after an inspection finds no pothole.
- Cities decide what counts as one report. Compare ranks with care. Differences of a day or two between cities mean little.
- Seattle's file is transportation department work orders, not 311 calls.
- Boston's 2025 file stopped updating on June 9, 2026, so its unclosed share is as of that date.
- San Francisco, Los Angeles, San Antonio, Miami, Nashville and Philadelphia are not included. Their open data has no clean pothole category or does not cover the full year.

## Related datasets

- [Work truck street parking rules](https://huggingface.co/datasets/winsparking/commercial-vehicle-overnight-street-parking-rules)
- [U.S. truck parking rates](https://huggingface.co/datasets/winsparking/us-truck-parking-daily-monthly-rates)

## License and citation

CC BY 4.0. Cite as: Wins Parking, "U.S. Pothole Clock," version 1, December 22, 2026, https://winsparking.com/data/pothole-repair-times, CC BY 4.0. Source records belong to each city; links are in cities.csv.
