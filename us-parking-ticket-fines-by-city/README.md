# U.S. Parking Ticket Fines by City

What a parking ticket costs in the 50 most populous U.S. cities, taken from each city's own official fine schedule. Published by [Park Graph](https://parkgraph.com). Checked November 13, 2026.

## Key findings

- **Expired meter:** San Francisco is highest at **$108** (Downtown Core, from July 1, 2026). The median top meter fine across 30 cities is **$42**. Jacksonville is lowest at $15.
- **Fire hydrant:** Portland, OR is highest at **$155**, then Chicago at $150. The median across 26 cities is **$83.50**.
- **Disabled space without a placard:** Arlington, TX is highest at **$645** total due for a first offense, then Austin ($519) and San Francisco ($518). The median across 26 cities is **$287.50**.
- **Late penalties:** in 9 cities the late penalty equals or exceeds the fine. Omaha is steepest at 125% ($20 on a $16 ticket).
- **Fastest late penalties:** Milwaukee, Atlanta and Virginia Beach add them at 14 days.

## Columns

| Column | Meaning |
|---|---|
| city, state | City and state |
| population_2024 | July 1, 2024 population, U.S. Census Bureau Vintage 2024 (SUB-IP-EST2024-ANNRNK) |
| violation | expired meter, street cleaning, no parking zone, fire hydrant, disabled space, double parking, no meter receipt, overtime meter, or "not published" |
| fine_usd | Amount due when paid on time, as the city publishes it |
| late_penalty_usd | First increase over the on-time amount |
| late_penalty_days | Days after issue when the late penalty applies |
| zone_or_note | Zone, district, offense tier or fee note. Multi-tier fines are separate rows |
| source_title, source_url | The city's official source |
| source_date_or_effective_date | Date on the schedule, where published |
| checked_on | Date the source was read |

## Coverage

173 rows across all 50 cities. 33 cities have at least one verified fine. 17 cities publish no per-violation amounts on any official page we could reach; each has one "not published" row with the URL checked. Some schedules are dated (Detroit 2014; Denver, El Paso and Charlotte 2022). Sources are limited to official city, municipal-code, court and parking-authority pages. No news articles, aggregators or estimates.

## Why this matters

Fake QR code stickers on parking signs have become a common scam: drivers scan, pay a fake site, and still get a ticket. Park Graph gives every lot a one-of-a-kind sign code so fakes get flagged. See [parkgraph.com/security](https://parkgraph.com/security) and [parkgraph.com/qr-code-parking-payment](https://parkgraph.com/qr-code-parking-payment).

## Related datasets

- [U.S. city parking meter rates](https://huggingface.co/datasets/winsparking/us-city-parking-meter-rates)
- [U.S. parking app convenience fees](https://huggingface.co/datasets/winsparking/us-parking-app-fees)
- [U.S. parking QR code scam warnings](https://huggingface.co/datasets/winsparking/us-parking-qr-code-scam-warnings)
- [U.S. airport parking rates](https://huggingface.co/datasets/winsparking/us-airport-parking-rates)

## License and citation

CC BY 4.0. Cite as: Park Graph, "U.S. Parking Ticket Fines by City," version 2, November 13, 2026, https://parkgraph.com/data, CC BY 4.0.

## Load it

```python
import pandas as pd
df = pd.read_csv("https://raw.githubusercontent.com/winsparking/open-data/main/us-parking-ticket-fines-by-city/us-parking-ticket-fines-by-city.csv")
```
