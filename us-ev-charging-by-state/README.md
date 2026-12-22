# U.S. EV Charging by State

Public charging per resident and per registered EV, new chargers each month, and how much fast charging is fast enough to use on a trip. All 50 states and DC. Published by [ChargingNear.me](https://chargingnear.me).

## Key findings

- **Vermont has the most public ports per person:** 219.34 per 100,000 residents. Louisiana has the fewest: 18.73.
- **Wyoming has the most public ports per EV:** 119.68 per 1,000 EVs. Hawaii has the fewest: 25.01.
- **7,054 of 16,375 fast-charging stations** have 4 or more ports at 150 kW.

## Files

| File | Rows | What it holds |
|---|---|---|
| [state-charging-rankings.csv](state-charging-rankings.csv) | 51 | Stations and ports per resident and per EV |
| [us-ev-chargers-per-ev-by-state.csv](us-ev-chargers-per-ev-by-state.csv) | 51 | Public ports per 1,000 registered EVs |
| [us-fast-charging-by-state-practical.csv](us-fast-charging-by-state-practical.csv) | 51 | Fast stations with 4 or more ports and 150 kW |
| [monthly-growth-by-state.csv](monthly-growth-by-state.csv) | 204 | New stations and ports each month, by state |

## How we checked it

- State station totals were compared with the station file. The gap is 22 of 85,803 records, one day of updates.
- Per-resident rates were recomputed for all 51 rows. All match.

## Source and method

Station records come from the U.S. Department of Energy Alternative Fuels Data Center (AFDC). Column meanings and full methods: https://chargingnear.me/data. The live files are rebuilt every day. This is the December 22, 2026 edition.

## License and citation

CC BY 4.0. AFDC station facts are U.S. public domain. Cite as: ChargingNear.me, "State public charging per resident and per EV," US EV Charging Open Data, December 22, 2026, https://chargingnear.me/data, CC BY 4.0.
