# Can You Get Food While You Charge? Every U.S. Fast Charger Checked

How far it is from each of 14,046 public fast-charging locations to food, coffee, a store, a hotel and a park, and how many are within a 5-minute walk. Published by [ChargingNear.me](https://chargingnear.me). Checked December 24, 2026.

Charts, full tables and answers: [chargingnear.me/data/food-near-fast-chargers](https://chargingnear.me/data/food-near-fast-chargers)

## Key findings

- **91% of fast chargers have food within a 5-minute walk.** 71% have it within 500 feet. The middle location is 302 feet from food.
- **Coffee is harder to find.** 60% have a coffee shop within a 5-minute walk.
- **689 locations have nothing:** no food, coffee or store within a 5-minute walk. That is 4.9% of them.
- **EVgo does best** among networks with 100 or more locations, with food near 99% of them. Electrify America is at 97%, Tesla 97% and ChargePoint 86%.
- **Nevada leads the states** with 100 or more locations, at 96%. New Mexico is last at 82%.

## By network

| Network | Locations | Food within 5 minutes | Coffee within 5 minutes | Store within 5 minutes | Nothing within 5 minutes |
|---|---|---|---|---|---|
| EVgo | 1,127 | 99% | 68% | 99% | 0.1% |
| Walmart | 172 | 99% | 64% | 99% | 0.0% |
| Rivian Adventure Network | 174 | 98% | 77% | 98% | 0.6% |
| FPL EVolution | 109 | 97% | 80% | 94% | 1.8% |
| Electrify America | 1,222 | 97% | 76% | 97% | 1.1% |
| Tesla | 3,365 | 97% | 73% | 97% | 0.4% |
| IONNA | 242 | 96% | 61% | 98% | 0.4% |
| EVCS | 214 | 94% | 70% | 92% | 4.7% |
| Universal EV Chargers | 110 | 91% | 36% | 88% | 3.6% |
| FLO | 100 | 89% | 58% | 90% | 4.0% |
| ChargePoint | 2,385 | 86% | 54% | 83% | 8.4% |
| Francis Energy | 153 | 84% | 40% | 90% | 5.9% |
| EV Connect | 723 | 84% | 44% | 79% | 9.3% |
| Red E Charge | 622 | 83% | 46% | 83% | 9.0% |
| Blink | 641 | 83% | 41% | 78% | 9.0% |
| Ford Charge | 345 | 81% | 41% | 79% | 13.3% |
| ViaLynk | 141 | 77% | 45% | 77% | 12.1% |

## Files

| File | Rows | What it holds |
|---|---|---|
| [food-near-fast-chargers.csv](food-near-fast-chargers.csv) | 14,046 | One row per fast-charging location |
| [by-network.csv](by-network.csv) | 17 | Networks with 100 or more locations |
| [by-state.csv](by-state.csv) | 51 | All 50 states and DC |

### Columns

- `feet_to_food / feet_to_coffee / feet_to_store / feet_to_hotel / feet_to_park`: Straight-line feet to the closest one
- `restaurants_in_5_min_walk, coffee_shops_in_5_min_walk, stores_in_5_min_walk`: How many are within a quarter mile (1,320 feet)
- `nothing_in_5_min_walk`: True when there is no food, coffee or store within a quarter mile
- `fast_ports / max_kw`: Fast-charging ports and the highest listed power
- `pct_food, pct_coffee, pct_store, pct_hotel, pct_nothing`: Share of locations

## How we counted

We took every public fast-charging station in the federal station file on December 23, 2026, and joined records of the same network within 150 meters into one location. We then measured the distance to 2.6 million restaurants, coffee shops, stores, hotels and parks in the December 2026 Overture Maps release. Places marked closed, or listed with low confidence, were left out. A store means a convenience store, gas station shop, grocery, pharmacy, discount or department store, or mall. A 5-minute walk is a quarter mile.

## Limits

Distances are straight lines. A fence, a highway or a missing sidewalk can make the walk longer. Opening hours were not checked, so a place may be closed when you arrive. Vending machines and restrooms are not in the data.

## Sources

- [Alternative Fuels Data Center station file, U.S. Department of Energy](https://afdc.energy.gov/fuels/electricity_locations.html)
- [Overture Maps places, release 2026-12-16](https://docs.overturemaps.org/guides/places/)

## Load it

```python
import pandas as pd

df = pd.read_csv("https://raw.githubusercontent.com/winsparking/open-data/main/food-and-coffee-near-ev-fast-chargers/food-near-fast-chargers.csv")
```

The same tables are on [Hugging Face](https://huggingface.co/datasets/winsparking/food-and-coffee-near-ev-fast-chargers).

## License and citation

CC BY 4.0 for the measurements. Station facts are U.S. public domain. Places data comes from Overture Maps Foundation under CDLA Permissive 2.0.

Cite as: ChargingNear.me, "Can You Get Food While You Charge? Every U.S. Fast Charger Checked," December 24, 2026, https://chargingnear.me/data/food-near-fast-chargers

Find a charger on your route: [EV trip planner](https://chargingnear.me/tools/trip-planner).
