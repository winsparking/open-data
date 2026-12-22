# U.S. National Park EV Charging

Which national parks have EV charging, and how far each visitor center is from the nearest public fast charger by road. 429 National Park Service units, 714 visitor centers, 270 public charging locations inside park boundaries. Published by [ChargingNear.me](https://chargingnear.me). Data as of December 22, 2026.

## Key findings

- **42 of the 63 national parks have no public EV charging listed** in the federal station file or on National Park Service place pages.
- **2 of the 63 have a public DC fast charger inside the boundary:** Everglades (1 port, Ernest F. Coe Visitor Center) and Gateway Arch (6 ports, at a casino on the East St. Louis side of the boundary).
- **Yosemite has the most charging of the 63:** 9 public locations and 81 Level 2 ports.
- **The longest drive in the lower 48 is in Big Bend:** Rio Grande Village Visitor Center is 113.3 road miles from the nearest public fast charger.
- **The median drive** from a national park visitor center to a fast charger is 19.7 miles. 34 of 175 visitor centers are more than 50 miles away.

### Longest drives to a fast charger, lower 48 and Hawaii (one visitor center per park)

| Park | Visitor center | Road miles | Nearest public fast charger |
|---|---|---|---|
| Big Bend National Park | Rio Grande Village Visitor Center | 113.3 | Frontier Travel Center - Tesla Supercharger (Frontier Travel), Presidio, TX |
| Glacier National Park | St. Mary Visitor Center | 109.2 | TOWN PUMP WF#2 STA 2, Whitefish, MT |
| Canyonlands National Park | Hans Flat Ranger Station | 84.6 | Green River Coffee (Green River, UT), Green River, UT |
| Sequoia & Kings Canyon National Parks | Cedar Grove Visitor Center | 79.8 | SKN Property- 550 S Clovis Ave, Fresno, CA |
| Theodore Roosevelt National Park | North Unit Visitor Center | 71.2 | Dickinson, ND - Tesla Supercharger, Dickinson, ND |
| Great Basin National Park | Lehman Caves Visitor Center | 66.6 | Ely, NV - Tesla Supercharger, Ely, NV |
| Guadalupe Mountains National Park | Dog Canyon Ranger Station | 65.6 | Arby's - Carlsbad, Carlsbad, NM |
| Capitol Reef National Park | Capitol Reef National Park Visitor Center | 61.5 | RMP Ivie Creek (Salina, UT), Salina, UT |
| Voyageurs National Park | Crane Lake Visitor Center | 57.4 | Ely Trailhead, Ely, MN |
| Yellowstone National Park | Fishing Bridge Visitor Center and Trailside Museum | 53.7 | Gardiner, MT, Gardiner, MT |

The Glacier figure is the route with Going-to-the-Sun Road closed. In summer, with the road open, it is about 76 miles. The Voyageurs route uses unpaved forest roads; by main roads it is about 90 miles.

## Files

| File | Rows | What it holds |
|---|---|---|
| parks.csv | 429 | One row per NPS unit: charging inside, ports, nearest and farthest visitor center, nearest fast charger to the boundary |
| visitor_centers.csv | 714 | One row per visitor center: road miles to the nearest public fast charger, and its name, network and ports |
| stations_inside_parks.csv | 270 | Every public charging location inside a park boundary |

`public_charging_listed` says where the charging was found: the federal station file, NPS place pages, both, or neither. `is_national_park` marks the 63 units with national park status. `*_station_id` is the station ID in the federal file; `*_url` opens that station on ChargingNear.me.

## Method

1. **Stations:** every open, public, unrestricted station in the U.S. Department of Energy Alternative Fuels Data Center (AFDC) file: 83,214 locations, 16,099 with DC fast charging. Fast chargers limited to one car brand's drivers are left out.
2. **Inside a park:** the station's coordinates fall inside the official NPS boundary polygon.
3. **Second source:** NPS place and visitor center pages tagged "Electric Car Charging Station" in the NPS data API. Pages that only list phone-charging outlets are not counted.
4. **Distance:** shortest road distance from each NPS visitor center coordinate, routed over OpenStreetMap roads with OSRM. Visitor centers reached by boat, plane or trail have a straight-line distance only.

## How we checked it

- Station locations were tested two ways: the boundary polygon, and the park name the federal file itself assigns.
- A second routing engine, Valhalla, measured 174 of the 175 national park visitor center routes. 171 agree within 2 miles or 8%. The other three carry a note in the file.
- One NPS coordinate with a wrong sign (Belmont-Paul Women's Equality) was corrected.

## Limits

- "None listed" means neither source lists public charging. It does not prove there is none. Call the park before you rely on it.
- Park staff and fleet chargers are not counted.
- A few Level 2 locations inside parks serve Teslas only. The hours column says so.
- Boundaries can include private land and highways. Santa Monica Mountains and the Mississippi River units run through cities, which is why their counts are high.
- Many park roads close in winter. Check road status with the park.
- Chargers open and close weekly. Live status is at [chargingnear.me](https://chargingnear.me).

## Sources

- U.S. DOE Alternative Fuels Data Center: https://afdc.energy.gov/data_download
- NPS unit boundaries: https://irma.nps.gov/DataStore/Reference/Profile/2224545
- NPS data API: https://www.nps.gov/subjects/developer/api-documentation.htm
- Road network: OpenStreetMap contributors, https://www.openstreetmap.org/copyright

## Related datasets

- [How far to the next fast charger](https://huggingface.co/datasets/winsparking/us-ev-fast-charging-backup-distances)
- [NEVI fast-charging gaps](https://huggingface.co/datasets/winsparking/us-ev-fast-charging-nevi-gaps)
- [U.S. public EV charging stations](https://huggingface.co/datasets/winsparking/us-public-ev-charging-stations)

## License and citation

CC BY 4.0. Cite as: ChargingNear.me, "U.S. National Park EV Charging," version 1, December 22, 2026, https://chargingnear.me/data/national-park-ev-charging, CC BY 4.0. Not affiliated with the National Park Service.
