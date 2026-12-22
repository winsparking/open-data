# Where Are the EV Charging Gaps on U.S. Highways?

Every stretch of U.S. Interstate and U.S. highway longer than 50 miles without a fast charger, and every fast-charging station tested against the federal NEVI minimums. Published by [ChargingNear.me](https://chargingnear.me).

## Key findings

- **954 stretches run more than 50 miles** with no fast charger within 1 mile of the highway, the federal measure.
- **842 stretches** remain when chargers up to 5 miles off the highway count.
- **The longest is 455.5 miles,** on US-160 in Kansas.
- **2,682 of 16,375 fast stations (16%) meet the federal minimums:** four CCS ports at 150 kW each, within 1 mile of a designated corridor.

## Files

| File | Rows | What it holds |
|---|---|---|
| [us-highway-charging-gaps.csv](us-highway-charging-gaps.csv) | 954 | Gaps by the 1-mile federal measure |
| [us-highway-practical-charging-gaps.csv](us-highway-practical-charging-gaps.csv) | 842 | Gaps by the driver's measure, 5 miles off the highway |
| [us-highway-gap-nearby-fast-chargers.csv](us-highway-gap-nearby-fast-chargers.csv) | 2,960 | Fast chargers 1 to 5 miles off the highway inside a gap |
| [us-nevi-corridor-coverage.csv](us-nevi-corridor-coverage.csv) | 711 | Corridor miles that meet the 50-mile rule |
| [us-nevi-station-check.csv.gz](us-nevi-station-check.csv.gz) | 16,375 | Every fast station and why it passes or fails |

## How we checked it

- Every nearby charger ties to a gap in the gap file, and all sit 1 to 5 miles off the highway.
- Fast station totals match the state file: 16,375.

## Source and method

Station records come from the U.S. Department of Energy Alternative Fuels Data Center (AFDC). Column meanings and full methods: https://chargingnear.me/data. The live files are rebuilt every day. This is the December 22, 2026 edition.

## License and citation

CC BY 4.0. AFDC station facts are U.S. public domain. Cite as: ChargingNear.me, "U.S. highway charging gaps," US EV Charging Open Data, December 22, 2026, https://chargingnear.me/data, CC BY 4.0.
