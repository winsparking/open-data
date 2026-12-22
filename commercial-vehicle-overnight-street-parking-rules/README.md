# Can You Park a Work Truck on the Street Overnight?

Weight, length and time limits for work trucks on public streets in 15 U.S. cities in 12 states, read from city codes on December 12, 2026. Published by [Wins Parking](https://winsparking.com). Page: https://winsparking.com/data/work-truck-street-parking-rules

## Files

| File | Rows | What it holds |
|---|---|---|
| [commercial_vehicle_street_rules.csv](commercial_vehicle_street_rules.csv) | 15 | One row per city |
| [thresholds.csv](thresholds.csv) | 31 | Each weight, size and time limit |
| [source_register.csv](source_register.csv) | 27 | City codes and pages |

Typed Parquet tables and the full package are on [Hugging Face](https://huggingface.co/datasets/winsparking/commercial-vehicle-overnight-street-parking-rules).

## Limits

These are 15 selected cities, not a national count. Empty, rated, gross and registered weight are different things, and the file keeps them apart. HOA rules and private lots are not covered. General information, not legal advice.

Method: [METHODS.md](METHODS.md).

## License and citation

Licenses differ by component. See [LICENSE.md](LICENSE.md).

Cite as: Wins Parking, "Commercial Vehicle and Work-Truck Street-Parking Rules," December 12, 2026.
