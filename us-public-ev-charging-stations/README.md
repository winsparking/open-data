# U.S. Public EV Charging Stations

Every public EV charging station record in the United States: 85,803 rows with address, network, plugs, ports, power, hours and coordinates. 83,007 fast ports and 187,390 Level 2 ports. Published by [ChargingNear.me](https://chargingnear.me).

## Files

| File | Rows | What it holds |
|---|---|---|
| [public-charging-stations.csv.gz](public-charging-stations.csv.gz) | 85,803 | One row per station record. pandas opens .gz directly |

## How we checked it

- 99.1% of the station IDs appear in our own copy of the federal file. The rest are newer or older by a day or more.
- Fast port counts match the federal file on 99.9% of matched rows. States match on 100%.
- No station ID appears twice.

## Source and method

Station records come from the U.S. Department of Energy Alternative Fuels Data Center (AFDC). Column meanings and full methods: https://chargingnear.me/data. The live files are rebuilt every day. This is the December 22, 2026 edition.

## License and citation

CC BY 4.0. AFDC station facts are U.S. public domain. Cite as: ChargingNear.me, "Public charging stations," US EV Charging Open Data, December 22, 2026, https://chargingnear.me/data, CC BY 4.0.

## Load it

```python
import pandas as pd
df = pd.read_csv("https://raw.githubusercontent.com/winsparking/open-data/main/us-public-ev-charging-stations/public-charging-stations.csv.gz")
```
