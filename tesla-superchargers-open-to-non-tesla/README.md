# Which Tesla Superchargers Are Open to Non-Tesla EVs?

Every public Tesla Supercharger in the United States, and who can charge there: all EVs, NACS-equipped or adapter EVs, or Teslas only. 3,388 locations and 41,379 stalls. Published by [ChargingNear.me](https://chargingnear.me). Data as of December 22, 2026.

## Key findings

- **72.7% of U.S. Superchargers are open to other brands:** 2,464 of 3,388 locations, with 31,127 stalls.
- **338 locations take any EV with a CCS or NACS port.** 332 of them list a built-in CCS adapter, so you do not need your own.
- **909 locations are Tesla-only.**
- **Older sites are the closed ones.** 1% of sites opened before 2019 take other brands. 94% of sites opened in 2021 or later do.
- **Among states with 20 or more sites, Oklahoma is the most open at 88.4% and Michigan the least at 53.5%.**

### The 15 states with the most Superchargers

| State | Locations | Open to other EVs | Tesla only | % open |
|---|---|---|---|---|
| CA | 713 | 508 | 203 | 71.2 |
| FL | 268 | 220 | 48 | 82.1 |
| TX | 255 | 196 | 59 | 76.9 |
| NY | 133 | 83 | 49 | 62.4 |
| NJ | 116 | 90 | 26 | 77.6 |
| PA | 115 | 87 | 28 | 75.7 |
| VA | 115 | 92 | 22 | 80.0 |
| WA | 100 | 70 | 30 | 70.0 |
| GA | 94 | 78 | 16 | 83.0 |
| NC | 93 | 73 | 20 | 78.5 |
| MD | 81 | 63 | 18 | 77.8 |
| IL | 79 | 53 | 26 | 67.1 |
| AZ | 72 | 46 | 26 | 63.9 |
| CO | 69 | 55 | 13 | 79.7 |
| NV | 69 | 47 | 22 | 68.1 |

All 51 are in states.csv.

## Files

| File | Rows | What it holds |
|---|---|---|
| superchargers.csv | 3,388 | One row per location: address, stalls, who can charge, opening date, coordinates, link |
| states.csv | 51 | Counts by state and DC |

`who_can_charge` is the answer. "All EVs (CCS and NACS)" means a built-in adapter. "NACS-equipped or adapter EVs" means your car needs a NACS port or your brand's approved adapter. "Sources disagree" marks the few locations where the two sources conflict.

## Method

1. **Locations:** every open, public Tesla Supercharger in the U.S. Department of Energy Alternative Fuels Data Center (AFDC) station file.
2. **Who can charge:** the access note in the federal record. "Open to all vehicles," "NACS partner enabled" or "Open to Teslas only."
3. **Second source:** each location was matched to supercharge.info, a public list kept by Tesla owners.

## How we checked it

- Of 2,957 matched locations where both sources give an answer, 2,944 agree: 99.6%.
- Stall counts match at 98% of matched locations.
- The 13 conflicts are marked in the file, not guessed.

## Limits

- Tesla opens more sites every month. Check the Tesla app before you rely on one stop.
- Your car must be from a brand Tesla has approved, and some need an adapter from the maker.
- Superchargers under construction are not counted.

## Related datasets

- [U.S. public charging stations](https://huggingface.co/datasets/winsparking/us-public-ev-charging-stations)
- [National park EV charging](https://huggingface.co/datasets/winsparking/us-national-park-ev-charging)

## License and citation

CC BY 4.0. Cite as: ChargingNear.me, "Tesla Superchargers Open to Non-Tesla EVs," version 1, December 22, 2026, https://huggingface.co/datasets/winsparking/tesla-superchargers-open-to-non-tesla, CC BY 4.0. Sources: U.S. DOE Alternative Fuels Data Center (NREL) and supercharge.info.
