# Tesla Megacharger and Heavy-Duty EV Truck Charging Sites (U.S.)

Every public Tesla Megacharger in the United States, plus sites under construction, permitted and announced, and other heavy-duty truck charging sites from NREL. Maintained by [ChargingNear.me](https://chargingnear.me/tesla-megachargers). Checked daily.

## Snapshot: December 8, 2026

| Status | Tesla Megacharger sites | Stalls |
|---|---|---|
| Open (public) | 9 | 52 |
| Under construction | 2 | — |
| Permit filed | 9 | — |
| Announced | 3 | — |
| Unconfirmed | 3 | — |

Open public sites are in 5 states: California, Georgia, Illinois, North Carolina and Texas. Bloomington CA (6), Vernon CA (6), Tulare CA (4), Conley GA (8), Ellabell GA (6), Hodgkins IL (6), Charlotte NC (2), Mesquite TX (8), La Porte TX (6).

New in this version: Doraville, GA (Amoco, 7066 Buford Hwy NE) added as Permit filed, per Gwinnett County permit COMBLD2026-02622 (issued Nov. 23, 2026), 6 Megacharger posts.

## Counting rule

A site counts as **Open** only when Tesla announces it or two independent reports confirm it. Sites seen once on Tesla's map and absent from later public counts are listed as **Unconfirmed** (Urbandale IA, Ogallala NE, Riverdale UT). Fleet-only depots are flagged in `access` and are not counted as public.

## Files

- `tesla-megachargers.csv`: one row per site.
- `tesla-megachargers-changes.csv`: every status change with date.

## Fields

`site_id, kind (megacharger | hd), name, street, city, state, zip, latitude, longitude, location_precision, status, stalls, max_kw_per_stall, host, access, connector, network, tesla_location_id, hours, highway, exit, nrel_id, permit_number, first_seen_on, opened_on, expected_on, last_verified_on, page_url, source_urls`

## Sources

Tesla Find Us map and @TeslaCharging announcements; Texas TDLR TABS permit records; NREL Alternative Fuels Data Center (heavy-duty rows, public domain); Open Charge Map; Pilot Company location pages; Electrek, Drive Tesla Canada, TeslaNorth and TeslaOracle reporting. Every row lists its own `source_urls`.

## Live version

Map, site pages and daily-updated downloads: https://chargingnear.me/tesla-megachargers and https://chargingnear.me/data/tesla-megachargers

## Citation

ChargingNear.me (2026). *Tesla Megacharger and Heavy-Duty EV Truck Charging Sites (U.S.)*. https://chargingnear.me/data/tesla-megachargers

## License

CC BY 4.0. Attribution: "Data: ChargingNear.me". NREL-derived rows are public domain.

## Load it

```python
import pandas as pd
df = pd.read_csv("https://raw.githubusercontent.com/winsparking/open-data/main/tesla-megachargers-us/tesla-megachargers.csv")
```
