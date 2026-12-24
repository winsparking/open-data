# Do NYC Parking Tickets Get Dismissed? Odds by Violation

How often a hearing officer threw out a New York City parking or camera ticket, for every common violation. Based on all 13.2 million tickets given to passenger cars in 2025. Published by [Park Graph](https://parkgraph.com). Checked December 24, 2026.

Charts, full tables and answers: [parkgraph.com/data/nyc-parking-ticket-dismissal-rates](https://parkgraph.com/data/nyc-parking-ticket-dismissal-rates)

## Key findings

- **24% of passenger-car tickets that went to a hearing were dismissed.** Another 5% were cut to a lower fine, and 70% stood.
- **Only 9% of tickets were fought.** Hearings were decided on 1,194,473 of 13,172,928.
- **The best odds on a common ticket: no meter receipt shown.** 48% of 171,096 were dismissed.
- **Fire hydrant tickets are hard to beat** at 14%. Street cleaning is 18%, double parking 25%, an expired meter 33% and a school zone speed camera 15%.
- **Staten Island dismissed the largest share** of tickets written by a person, 31%. Manhattan dismissed the smallest, 23%.
- **Trucks are different.** 73% of commercial tickets that reached a decision got a reduced fine, because delivery fleets can join city programs that trade hearings for lower fines.

## Odds for the most fought tickets

| Violation | Hearings decided | Dismissed | Fine reduced | Tickets fought |
|---|---|---|---|---|
| No meter receipt shown | 171,096 | 48% | 2% | 17% |
| Front or back plate missing | 34,916 | 46% | 1% | 22% |
| Expired meter | 21,621 | 33% | 2% | 11% |
| No parking at posted times | 47,558 | 28% | 9% | 11% |
| Authorized vehicles only | 13,480 | 26% | 3% | 14% |
| Double parking | 36,722 | 25% | 8% | 18% |
| Bus lane camera, fixed | 49,747 | 24% | 3% | 8% |
| Expired meter, commercial meter zone | 14,841 | 23% | 9% | 8% |
| Expired or missing registration sticker | 57,957 | 21% | 0% | 22% |
| No standing at posted times | 109,566 | 20% | 9% | 17% |
| Commercial vehicle with platform lift down | 44,778 | 20% | 14% | 81% |
| Bus lane camera, on a bus | 13,442 | 18% | 11% | 8% |
| Bus camera, parked in a bus stop | 31,561 | 18% | 5% | 9% |
| Truck loading zone | 17,547 | 18% | 0% | 10% |
| Street cleaning | 97,310 | 18% | 2% | 6% |
| Bus stop | 31,285 | 17% | 10% | 23% |
| No stopping at posted times | 11,503 | 16% | 14% | 35% |
| No meter receipt shown, commercial meter zone | 32,406 | 16% | 25% | 57% |
| School zone speed camera | 77,730 | 15% | 3% | 2% |
| Double parking in Midtown | 16,755 | 14% | 16% | 70% |
| Fire hydrant | 59,714 | 14% | 2% | 10% |
| Expired or missing inspection sticker | 47,238 | 12% | 0% | 11% |
| Off-street lot, no standing | 11,245 | 12% | 3% | 7% |
| Commercial meter zone | 22,529 | 12% | 2% | 9% |
| Bus camera, double parked | 25,530 | 5% | 2% | 7% |

## Files

| File | Rows | What it holds |
|---|---|---|
| [dismissal-odds-by-violation.csv](dismissal-odds-by-violation.csv) | 46 | Passenger cars, every violation with 1,000 or more decisions |
| [dismissal-odds-by-borough.csv](dismissal-odds-by-borough.csv) | 5 | Passenger cars, tickets written by a person |
| [dismissal-odds-by-plate-and-camera.csv](dismissal-odds-by-plate-and-camera.csv) | 4 | Passenger against commercial plates, and camera tickets against the rest |

### Columns

- `hearings_decided`: Tickets with a hearing decision on file, after any appeal
- `dismissed`: Not guilty, or guilty and then reversed on appeal
- `reduced`: Guilty with a lower fine
- `guilty`: Guilty with the full fine, or upheld on appeal
- `pct_dismissed / pct_reduced`: Share of decided hearings
- `pct_of_tickets_fought`: Decided hearings as a share of all tickets of that kind
- `camera`: True for speed, red light and bus camera tickets
- `city_label`: The violation name used in the city file

## How we counted

We counted all 16,101,668 tickets with a 2025 issue date in the Open Parking and Camera Violations file from the NYC Department of Finance, as of December 24, 2026. The odds cover passenger plates only. A ticket with no hearing on file was paid, is unpaid, or was dropped before a hearing.

## Limits

People who fight a ticket often have a reason to, so these odds do not mean the same share of all tickets is wrong. Tickets still waiting for a decision are not counted. A few 2025 decisions may change on appeal. This is information, not legal advice.

## Sources

- [Open Parking and Camera Violations, NYC Department of Finance](https://data.cityofnewyork.us/d/nc67-uf89)

## Load it

```python
import pandas as pd

df = pd.read_csv("https://raw.githubusercontent.com/winsparking/open-data/main/nyc-parking-ticket-dismissal-rates/dismissal-odds-by-violation.csv")
```

The same tables are on [Hugging Face](https://huggingface.co/datasets/winsparking/nyc-parking-ticket-dismissal-rates).

## License and citation

CC BY 4.0. Use it for anything, and link back to the page above.

Cite as: Park Graph, "Do NYC Parking Tickets Get Dismissed? Odds by Violation," December 24, 2026, https://parkgraph.com/data/nyc-parking-ticket-dismissal-rates

Run a private lot and want fewer disputes? See [QR parking payments with clear receipts](https://parkgraph.com).
