# First and Last Freeze Dates by ZIP Code

When the first fall freeze and the last spring freeze usually come, for 33,543 U.S. ZIP codes. Built from official NOAA freeze records for 1991 to 2020. Made for jobsites that have to protect water lines, pumps, restrooms and fresh concrete. It works for gardens too. Published by [JOLT](https://joltrents.com).

## Key findings

- **Chicago's first freeze usually comes by November 5.** In 1 year in 10 it comes by October 24.
- **Denver has 165 days between its last and first freeze.** Dallas has 272.
- **Montana and Alaska freeze first.** The middle station in each has its first freeze by September 22.
- **At 180 of 6,835 weather stations a freeze can come in any month.** At 119 freezes are rare.

### Fifteen cities

| City | State | ZIP | Early first freeze (1 year in 10) | Usual first freeze | Usual last freeze | Late last freeze (1 year in 10) | Days between |
|---|---|---|---|---|---|---|---|
| Boston | MA | 02108 | October 29 | November 9 | April 4 | April 17 | 218 |
| New York | NY | 10001 | November 6 | November 20 | March 30 | April 9 | 236 |
| Pittsburgh | PA | 15222 | October 13 | October 27 | April 24 | May 11 | 186 |
| Philadelphia | PA | 19103 | November 4 | November 17 | March 30 | April 12 | 232 |
| Atlanta | GA | 30303 | November 4 | November 20 | March 15 | April 4 | 252 |
| Nashville | TN | 37203 | October 20 | October 31 | April 4 | April 21 | 209 |
| Detroit | MI | 48201 | October 17 | October 31 | April 21 | May 6 | 190 |
| Minneapolis | MN | 55401 | October 2 | October 16 | April 23 | May 7 | 175 |
| Chicago | IL | 60601 | October 24 | November 5 | April 10 | April 25 | 208 |
| Kansas City | MO | 64101 | October 21 | November 2 | April 4 | April 20 | 211 |
| Dallas | TX | 75201 | November 10 | November 29 | March 2 | March 19 | 272 |
| Denver | CO | 80202 | September 28 | October 12 | April 30 | May 13 | 165 |
| Boise | ID | 83702 | October 5 | October 21 | April 24 | May 9 | 179 |
| Salt Lake City | UT | 84101 | October 23 | November 8 | March 31 | April 19 | 224 |
| Seattle | WA | 98101 | November 4 | November 23 | March 8 | March 29 | 259 |

### Every state

The date at the middle weather station in the state.

| State | First freeze | Last freeze | Days between |
|---|---|---|---|
| AK | September 22 | May 16 | 124 |
| AL | November 9 | March 22 | 233 |
| AR | November 6 | March 27 | 224 |
| AZ | November 11 | March 31 | 224 |
| CA | November 28 | February 28 | 272 |
| CO | October 4 | May 11 | 143 |
| CT | October 18 | April 23 | 176 |
| DE | November 4 | April 7 | 209 |
| FL | December 28 | February 14 | 310 |
| GA | November 12 | March 21 | 236 |
| HI | No typical date | No typical date | No typical date |
| IA | October 10 | April 28 | 164 |
| ID | September 30 | May 15 | 133 |
| IL | October 21 | April 17 | 185 |
| IN | October 21 | April 21 | 181 |
| KS | October 20 | April 19 | 183 |
| KY | October 25 | April 15 | 192 |
| LA | November 24 | March 1 | 268 |
| MA | October 14 | April 27 | 168 |
| MD | November 3 | April 7 | 209 |
| ME | October 2 | May 8 | 146 |
| MI | October 11 | May 8 | 156 |
| MN | October 2 | May 5 | 149 |
| MO | October 24 | April 12 | 194 |
| MS | November 12 | March 16 | 239 |
| MT | September 22 | May 20 | 123 |
| NC | November 4 | April 1 | 217 |
| ND | September 27 | May 13 | 136 |
| NE | October 7 | May 2 | 157 |
| NH | October 4 | May 8 | 147 |
| NJ | October 27 | April 17 | 190 |
| NM | October 17 | April 29 | 167 |
| NV | October 3 | May 12 | 142 |
| NY | October 11 | May 4 | 160 |
| OH | October 21 | April 24 | 179 |
| OK | November 1 | April 5 | 209 |
| OR | October 22 | April 22 | 183 |
| PA | October 18 | April 29 | 172 |
| RI | October 24 | April 17 | 189 |
| SC | November 8 | March 26 | 230 |
| SD | October 1 | May 8 | 145 |
| TN | October 29 | April 7 | 203 |
| TX | November 15 | March 15 | 245 |
| UT | October 5 | May 11 | 145 |
| VA | October 28 | April 14 | 198 |
| VT | October 1 | May 13 | 141 |
| WA | October 22 | April 22 | 180 |
| WI | October 6 | May 5 | 154 |
| WV | October 20 | April 26 | 177 |
| WY | September 24 | May 21 | 124 |

## Files

| File | Rows | What it holds |
|---|---|---|
| zip_codes.csv | 33,543 | One row per ZIP code: early, usual and late dates for 32°F, days between, the weather station used and its distance |
| stations.csv | 6,835 | One row per NOAA station: the same dates for 32°F, 28°F and 24°F |
| states.csv | 50 | Middle, earliest and latest station in each state. DC has no station of its own; its ZIP codes use three in Maryland and Virginia |

Dates are month-day. **Early** first freeze: 1 year in 10 the first freeze comes by this date. **Usual:** half of years. **Late** last freeze: 1 year in 10 a freeze still comes after this date. `pattern` is `dates`, `rare` or `any month`. Dates are blank for `rare` and `any month`.

## Which date to use

- **Water lines and pumps:** be ready by the early first freeze, not the usual one.
- **Concrete:** plan cold weather protection from the early first freeze to the late last freeze.
- **Planting:** wait for the late last freeze.

## Method

1. Freeze dates come from the NOAA U.S. Climate Normals, 1991 to 2020, annual and seasonal file.
2. Each ZIP code gets one station within 40 miles. The match weighs distance and elevation: 1,000 feet of height difference counts as 20 miles.
3. ZIP codes with no station within 40 miles are left out.

## How we checked it

- **Against raw readings:** we rebuilt the dates for 12 airports from daily low temperatures. 23 of 24 usual dates came within 7 days. The widest gap was 8 days, at Seattle-Tacoma.
- **Against held-out stations:** we predicted each station from its best neighbor. Half were within 5 days. 9 in 10 were within 16 days. In the 11 western states half were within 8 days and 9 in 10 within 25.

## Limits

- **Cold valleys freeze sooner.** In the mountains your site can differ from the station by weeks. Check `station_miles`.
- These are 30-year records, not a forecast.
- Air temperature is measured about 5 feet up. The ground can freeze on a night the station reads 34°F.

## Related datasets

- [U.S. concrete pouring calendar](https://huggingface.co/datasets/winsparking/us-concrete-pouring-calendar)
- [U.S. data center construction projects](https://huggingface.co/datasets/winsparking/us-data-center-construction-projects)

## License and citation

CC BY 4.0. Cite as: JOLT, "First and Last Freeze Dates by ZIP Code," version 1, December 22, 2026, https://huggingface.co/datasets/winsparking/us-freeze-dates-by-zip, CC BY 4.0. Source: NOAA National Centers for Environmental Information. ZIP code names: GeoNames, CC BY 4.0.
