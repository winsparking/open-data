# How Far Is the Next Fast Charger?

The straight-line distance from each U.S. fast-charging location to the next one, for the day the first is down. 13,352 locations on December 12, 2026. In the lower 48 states and DC, 963 of 13,284 locations are more than 10 miles from another, 204 are more than 25 miles and 30 are more than 50. Published by [ChargingNear.me](https://chargingnear.me). Page: https://chargingnear.me/data/ev-charging-backup-distance

## Files

| File | Rows | What it holds |
|---|---|---|
| [charging_locations.csv](charging_locations.csv) | 13,352 | One row per location |
| [state_summary.csv](state_summary.csv) | 306 | Results by state and connector profile |
| [national_summary.csv](national_summary.csv) | 6 | National results by connector profile |
| [contiguous_48_dc_summary.csv](contiguous_48_dc_summary.csv) | 6 | Lower 48 states and DC |
| [all_over_50_mile_outliers_reviewed.csv](all_over_50_mile_outliers_reviewed.csv) | 32 | Every location over 50 miles, checked by hand |
| [record_to_location.csv](record_to_location.csv) | 16,264 | Which station records make up each location |
| [excluded_source_rows.csv](excluded_source_rows.csv) | 17 | Records left out |
| [data_dictionary.csv](data_dictionary.csv) | 66 | Column meanings |

Typed Parquet tables and the full package are on [Hugging Face](https://huggingface.co/datasets/winsparking/us-ev-fast-charging-backup-distances).

## Limits

Distances are straight lines, not driving miles. Chargers in Canada and Mexico are not counted. Whether a charger was working or free was not tested. The 53,322-row distance table is on Hugging Face because of its size.

Method: [METHODS.md](METHODS.md).

## License and citation

Licenses differ by component. See [LICENSE.md](LICENSE.md).

Cite as: ChargingNear.me, "U.S. EV Fast-Charging Locations: Distance to the Next Listed Site," December 12, 2026.
