# Tesla Share of New U.S. DC Fast-Charging Ports by Year

Tesla held 68.4% of new U.S. DC fast-charging ports at stations that opened in 2022. In 2026, through Nov. 12, its share is 31.2% (4,079 of 13,056).

Each row groups open public DC fast-charging ports in the 50 states and DC by the year the station opened.

| Column | Meaning |
|---|---|
| `year` | Station opening year ("Before 2021" groups earlier stations) |
| `tesla_ports` | DC fast ports at Tesla stations opened that year |
| `all_new_dc_fast_ports` | All DC fast ports at stations opened that year |
| `tesla_share_pct` | Tesla ports as a percent of all new DC fast ports |

## Source and method

ChargingNear.me analysis of U.S. Department of Energy Alternative Fuels Data Center (NREL) station data, synced Nov. 12, 2026. Counts cover open public DC fast-charging stations. Ports added later at an existing station count in the year the station opened. Stations since closed are not counted.

- Data page: https://chargingnear.me/data/tesla-share-of-new-fast-charging-ports
- Press release: https://chargingnear.me/press/tesla-share-new-fast-charging-ports-2026
- All ChargingNear.me open data: https://chargingnear.me/data

## Cite as

ChargingNear.me (2026). Tesla Share of New U.S. DC Fast-Charging Ports by Year. https://chargingnear.me/data/tesla-share-of-new-fast-charging-ports. License: CC BY 4.0.

## Load it

```python
import pandas as pd
df = pd.read_csv("https://raw.githubusercontent.com/winsparking/open-data/main/us-ev-tesla-share-new-fast-charging-ports/tesla-share-of-new-fast-charging-ports.csv")
```
