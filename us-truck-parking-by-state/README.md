# U.S. Truck Parking by State

Truck parking supply by state from the two official sources that publish state tables:

| Config | Source | Rows | What it holds |
|---|---|---|---|
| `fhwa_2014` | FHWA Jason's Law survey report (2015), Table 4, 2014 data | 50 | Public, private and total truck spaces, public facilities, spaces per 100K daily truck VMT and per 100 miles of NHS |
| `atri_2024` | ATRI/AASHTO state findings (April 2025), 2024 data | 47 | Public rest-area truck spaces, spaces per 1M truck VMT and per 100 miles of NHS |

The two use different definitions and units. Don't compare them directly.

## Key facts

- 2014: 308,920 truck spaces nationally, only 11.7% public (36,222 public, 272,698 private).
- Fewest spaces relative to truck traffic in 2014 (per 100K daily truck VMT): Rhode Island 31.4, California 53.7, Tennessee 54.2, Delaware 56.1, Connecticut 60.2.
- Most reliant on private truck stops in 2014: Oklahoma (39.9 private spaces per public space), Louisiana 35.8, Arkansas 32.4.
- 2024: California has the fewest public rest-area spaces relative to truck traffic, 0.03 per 1M truck VMT.
- FHWA's 2019 update put the national total at about 313,000 spaces; ATRI estimates one space for every 11 truck drivers.

FHWA's third Jason's Law survey closed February 27, 2026; no results were published as of November 5, 2026.

Sources: [FHWA Table 4](https://ops.fhwa.dot.gov/freight/infrastructure/truck_parking/jasons_law/truckparkingsurvey/ch3.htm), [ATRI Truck Parking Index](https://truckingresearch.org/2025/04/truck-parking-index/).

Park Graph handles [truck parking payments](https://parkgraph.com) for lot owners who want to rent spaces to drivers.

## About the publisher

Compiled by [Park Graph](https://parkgraph.com), QR code parking payment software for lots of every size across the United States. Park Graph replaces gates, meters and kiosks with one printed sign, and its [patent-pending protections](https://parkgraph.com/security) stop fake QR stickers. See how [QR code parking payment](https://parkgraph.com/qr-code-parking-payment) works or [compare plans](https://parkgraph.com/pricing).

## Related datasets

- [winsparking/us-airport-parking-rates](https://huggingface.co/datasets/winsparking/us-airport-parking-rates)
- [winsparking/us-city-parking-meter-rates](https://huggingface.co/datasets/winsparking/us-city-parking-meter-rates)
- [winsparking/us-parking-app-fees](https://huggingface.co/datasets/winsparking/us-parking-app-fees)
- [winsparking/parking-qr-code-scam-warnings-global](https://huggingface.co/datasets/winsparking/parking-qr-code-scam-warnings-global)
- [winsparking/us-ev-fast-charging-nevi-gaps](https://huggingface.co/datasets/winsparking/us-ev-fast-charging-nevi-gaps)

## License and citation

CC BY 4.0. Every row links to its public source.

Cite as: Park Graph, "U.S. Truck Parking by State," November 5, 2026, https://huggingface.co/datasets/winsparking/us-truck-parking-by-state, CC BY 4.0. Underlying data: FHWA and ATRI/AASHTO.

## Load it

```python
import pandas as pd
df = pd.read_csv("https://raw.githubusercontent.com/winsparking/open-data/main/us-truck-parking-by-state/truck-parking-fhwa-2014.csv")
```
