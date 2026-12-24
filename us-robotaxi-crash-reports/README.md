# Robotaxi Crashes in the U.S.: Every Report, by City

Every self-driving vehicle crash that companies have reported to the federal government since June 2025: 1,946 crashes, with the city, the company, what was hit and how fast the robotaxi was going. Published by [Wins Parking](https://winsparking.com). Checked December 24, 2026.

Charts, full tables and answers: [winsparking.com/data/robotaxi-crash-reports](https://winsparking.com/data/robotaxi-crash-reports)

## Key findings

- **1,946 crashes were reported** for June 2025 into November 2026. San Francisco had the most, 469, then Los Angeles with 318 and Austin with 262.
- **In 51% of them the robotaxi was not moving.** Its speed was 0 mph just before the crash in 1,000 of 1,946 reports.
- **170 happened in parking lots and garages,** 9% of the total.
- **208 crashes (11%) involved an injury,** most of them minor. 7 were serious. Two people died. In both reports, another vehicle also struck the person.
- **31 involved a pedestrian, cyclist or scooter rider.** Cars and SUVs were the other party in 54%.
- Do not use these counts to rank companies. The companies drive very different numbers of miles, and the reports do not include miles.

## Cities with the most reports

| City | Crashes | With an injury | In parking lots | Robotaxi stopped | Companies |
|---|---|---|---|---|---|
| San Francisco, CA | 469 | 36 | 5 | 317 | Waymo, Zoox |
| Los Angeles, CA | 318 | 54 | 14 | 183 | Waymo |
| Austin, TX | 262 | 24 | 45 | 126 | Waymo, Tesla, Avride, Zoox |
| Phoenix, AZ | 127 | 11 | 25 | 64 | Waymo, Zoox |
| Atlanta, GA | 104 | 16 | 4 | 56 | Waymo, May Mobility |
| Dallas, TX | 91 | 11 | 10 | 24 | Avride, Waymo, Tesla |
| Las Vegas, NV | 59 | 6 | 6 | 26 | Zoox, Motional, Waymo |
| Tempe, AZ | 58 | 7 | 15 | 24 | Waymo |
| Miami, FL | 48 | 1 | 6 | 22 | Waymo, Zoox |
| Scottsdale, AZ | 33 | 5 | 5 | 13 | Waymo |
| Houston, TX | 31 | 2 | 7 | 7 | Waymo, Nuro, Tesla, Bot Auto |
| Santa Monica, CA | 26 | 5 | 3 | 14 | Waymo, Zoox |
| Inglewood, CA | 18 | 4 | 0 | 10 | Waymo |
| Nashville, TN | 17 | 1 | 1 | 12 | Waymo |
| Orlando, FL | 17 | 1 | 5 | 9 | Waymo, MOIA (Volkswagen) |
| Beverly Hills, CA | 15 | 2 | 1 | 5 | Waymo, MOIA (Volkswagen) |
| Mountain View, CA | 15 | 1 | 1 | 9 | Waymo, Nuro |
| West Hollywood, CA | 13 | 1 | 1 | 9 | Waymo |
| Culver City, CA | 12 | 0 | 0 | 6 | Waymo, Zoox |
| Palo Alto, CA | 11 | 1 | 0 | 8 | Waymo |

## Files

| File | Rows | What it holds |
|---|---|---|
| [robotaxi-crashes.csv](robotaxi-crashes.csv) | 1,946 | One row per crash |
| [robotaxi-crashes-by-city.csv](robotaxi-crashes-by-city.csv) | 91 | City totals |
| [robotaxi-crashes-by-company.csv](robotaxi-crashes-by-company.csv) | 20 | Company totals |
| [robotaxi-crashes-by-month.csv](robotaxi-crashes-by-month.csv) | 18 | Month totals |

### Columns

- `incident_id / report_id`: Identifiers from the federal file
- `company`: Company that filed the report
- `month`: Month of the crash
- `road_type`: Street, intersection, highway, parking lot and so on
- `crash_with`: The other vehicle, person or object
- `worst_injury`: Worst injury reported by anyone involved
- `robotaxi_speed_mph`: Speed just before the crash
- `robotaxi_movement / other_party_movement`: What each was doing just before the crash
- `human_operator`: Whether a person was in the vehicle or operating it remotely
- `automation`: Whether the automated system was confirmed on

## How we counted

We used the automated driving system file that NHTSA collects under its Standing General Order. We kept the newest version of each report and one report per crash, so 2,008 rows became 1,946 crashes. Vehicles with driver-assistance systems, such as a privately owned car on Autopilot or Full Self-Driving, are in a separate federal file and are not counted here.

## Limits

Companies must report a crash when it meets the federal rules, such as an injury, a tow, an airbag, or property damage above the set amount. Some reports are filed late or changed later. The newest month is not complete. The reports say what the company knew, not who was at fault. NHTSA removes exact dates and places.

## Sources

- [Standing General Order on Crash Reporting, NHTSA](https://www.nhtsa.gov/laws-regulations/standing-general-order-crash-reporting)

## Load it

```python
import pandas as pd

df = pd.read_csv("https://raw.githubusercontent.com/winsparking/open-data/main/us-robotaxi-crash-reports/robotaxi-crashes.csv")
```

The same tables are on [Hugging Face](https://huggingface.co/datasets/winsparking/us-robotaxi-crash-reports).

## License and citation

CC BY 4.0. The federal records are U.S. public domain.

Cite as: Wins Parking, "Robotaxi Crashes in the U.S.: Every Report, by City," December 24, 2026, https://winsparking.com/data/robotaxi-crash-reports

Planning a robotaxi hub, charging yard or pickup zone? See [robotaxi and EV charging site design and build](https://winsparking.com/design-build).
