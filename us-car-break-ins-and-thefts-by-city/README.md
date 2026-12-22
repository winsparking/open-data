# When and Where Do Car Break-Ins Happen?

Hour, day, month and place for 194,849 car break-ins and car thefts in 15 U.S. cities in 2025. Built from each city's own police records. Published by [Wins Parking](https://winsparking.com). Data as of December 22, 2026.

## Key findings

- **6 PM to midnight is the worst window.** It holds 36% of car break-ins and 38% of car thefts. An even spread would be 25%.
- **5 AM and 6 AM are the quietest hours.** Each holds about 2% of the day's reports.
- **Friday and Saturday lead.** Friday holds 15.7% of break-ins and Tuesday 13.4%.
- **The street is the most common place:** 40% of break-ins and 54% of thefts in the 7 cities that record it. Parking lots and garages hold 33% and 21%.
- **Atlanta, GA has the most break-ins per person of the 15,** 1,144.9 per 100,000 people. **Minneapolis, MN has the most car thefts,** 1,155.9.

### Car break-ins and thefts from vehicles

|  | City | Reports | Per 100,000 people | Busiest hour starts | Busiest day |
|---|---|---|---|---|---|
| 1 | Atlanta, GA | 6,058 | 1144.9 | 10 PM | Friday |
| 2 | Seattle, WA | 8,451 | 1076.9 | 10 PM | Friday |
| 3 | Nashville, TN | 7,476 | 1036.8 | 10 PM | Friday |
| 4 | Minneapolis, MN | 4,167 | 968.3 | 10 PM | Thursday |
| 5 | Charlotte, NC | 9,034 | 936.4 | No times | Saturday |
| 6 | Dallas, TX | 10,704 | 805.1 | 10 PM | Saturday |
| 7 | Washington, DC | 5,303 | 764.5 | 11 AM | Friday |
| 8 | Denver, CO | 5,500 | 742.6 | 6 PM | Friday |
| 9 | Baltimore, MD | 4,013 | 704.0 | 6 PM | Wednesday |
| 10 | Austin, TX | 6,906 | 688.8 | 10 PM | Friday |
| 11 | San Francisco, CA | 5,307 | 642.4 | 7 PM | Sunday |
| 12 | Kansas City, MO | 3,255 | 624.5 | 10 PM | Saturday |
| 13 | Detroit, MI | 3,536 | 544.8 | 10 PM | Saturday |
| 14 | Chicago, IL | 9,459 | 346.3 | 7 PM | Friday |
| 15 | New York, NY | 10,710 | 124.8 | 8 PM | Friday |

### Stolen vehicles

|  | City | Reports | Per 100,000 people | Busiest hour starts | Busiest day |
|---|---|---|---|---|---|
| 1 | Minneapolis, MN | 4,974 | 1155.9 | 10 PM | Saturday |
| 2 | Kansas City, MO | 5,784 | 1109.7 | 10 PM | Friday |
| 3 | Detroit, MI | 6,799 | 1047.5 | 10 PM | Friday |
| 4 | Baltimore, MD | 4,448 | 780.4 | 8 PM | Friday |
| 5 | Seattle, WA | 5,803 | 739.4 | 8 PM | Saturday |
| 6 | Denver, CO | 5,456 | 736.7 | 8 PM | Thursday |
| 7 | Dallas, TX | 9,226 | 693.9 | 10 PM | Saturday |
| 8 | Charlotte, NC | 6,119 | 634.2 | No times | Saturday |
| 9 | Nashville, TN | 4,097 | 568.2 | 10 PM | Sunday |
| 10 | Washington, DC | 3,918 | 564.8 | 5 PM | Friday |
| 11 | Chicago, IL | 15,137 | 554.1 | 10 PM | Saturday |
| 12 | Atlanta, GA | 2,737 | 517.3 | 8 PM | Saturday |
| 13 | Austin, TX | 4,268 | 425.7 | 10 PM | Saturday |
| 14 | San Francisco, CA | 3,285 | 397.7 | 6 PM | Friday |
| 15 | New York, NY | 12,919 | 150.5 | 8 PM | Wednesday |

## Files

| File | Rows | What it holds |
|---|---|---|
| cities.csv | 15 | Counts, rates, busiest hour and day for each city |
| by_hour.csv | 672 | Reports in each of the 24 hours, by city |
| by_day.csv | 210 | Reports by day of the week |
| by_month.csv | 360 | Reports by month |
| by_place.csv | 62 | Street, parking lot or garage, home property, or other, for the 8 cities that record a place |

No addresses, names or report numbers are published.

## Method

1. Every report of theft from a vehicle, vehicle burglary or vehicle theft that began in 2025, from each city's open data system.
2. One report counts once. Attempts, unfounded reports and follow-up reports are left out where the city marks them.
3. Times are local. Files stamped in universal time were converted.
4. The time is when the crime began. If the owner parked at 9 PM and found the glass at 7 AM, it counts at 9 PM.
5. Rates use Census population estimates for July 1, 2025.

## How we checked it

- **New York:** police announced 13,520 auto thefts for 2025. This file has 12,919 completed thefts. Attempts would bring it to 13,366, within 1.2%.
- **Washington, DC:** police list 5,372 thefts from auto and 3,945 vehicle thefts. This file has 5,303 and 3,918, within 1.3%.
- **San Francisco:** police list 3,054 vehicle thefts. This file has 3,285, 8% more. The two use different counting rules.
- **Time zones** were tested for every city by where midnight falls in the file. Detroit's clock field matched our conversion on every row.

## Limits

- **Police count differently.** Some cities include stolen plates or parts under theft from a vehicle. Compare hours and places with confidence, and ranks with care.
- Many break-ins are never reported.
- Overnight times lean early, because the clock starts when the owner last saw the car.
- Some reports are logged at exactly midnight or noon when the time is unknown. The busiest-hour column leaves those out. The hour file keeps them.
- Charlotte publishes dates without times, and records the type of property, not the street or lot.

## Related datasets

- [U.S. pothole repair times](https://huggingface.co/datasets/winsparking/us-pothole-repair-times)
- [Holiday and Sunday parking tickets](https://huggingface.co/datasets/winsparking/us-holiday-parking-tickets)

## License and citation

CC BY 4.0. Cite as: Wins Parking, "Car Break-Ins and Car Theft by City, Hour and Place," version 1, December 22, 2026, https://huggingface.co/datasets/winsparking/us-car-break-ins-and-thefts-by-city, CC BY 4.0. Source records belong to each city's police department.
