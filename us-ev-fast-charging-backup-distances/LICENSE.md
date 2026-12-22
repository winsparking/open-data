# Component licenses and attribution

## Nationwide source and derived analysis

Source: ChargingNear.me, US EV Charging Open Data, station export version 45, December 12, 2026.

https://chargingnear.me/data#us-nevi-station-check

The publisher attributes AFDC station facts to the U.S. government and makes ChargingNear.me's selection and IDs available under Creative Commons Attribution 4.0 International. The frozen source file is preserved as supplied. Its station inventory fields are used; its NEVI grades are not a finding of this study.

The original nationwide analysis tables, documentation, and chart in this package are offered under CC BY 4.0. Credit **ChargingNear.me** and identify the snapshot and method. State any changes made to the data.

License text: https://creativecommons.org/licenses/by/4.0/legalcode

## I-70 source input

The saved ChargingNear.me corridor response carries this attribution: AFDC station facts are U.S. public domain; ChargingNear.me's selection and IDs are CC BY 4.0. Credit ChargingNear.me. The response includes source attribution in its own metadata. The analysis only selects corridor entries with eligible AFDC records in the frozen nationwide input.

https://chargingnear.me/data/colorado#i-70-corridor-denver-to-grand-junction

## Routing component

Road routing uses OSRM and OpenStreetMap data. Credit **OpenStreetMap contributors** and **OSRM**. OpenStreetMap's database is available under the Open Data Commons Open Database License, version 1.0. Preserve that attribution and the applicable ODbL terms when redistributing the route database or raw response caches. The package does not relabel those components as solely CC BY 4.0.

- https://www.openstreetmap.org/copyright
- https://opendatacommons.org/licenses/odbl/1-0/
- https://project-osrm.org/

The routing component comprises `raw/osrm/`, `i70_modelled_road_alternatives.csv`, and `i70_modelled_road_alternatives.json`. Its source/cache links are retained for audit. The underlying road graph build date is unknown. Retrieval dates are in the cached responses.

## Original calculation code

The original Python calculation, verification, chart, and download scripts in this package are available under CC BY 4.0 with credit to ChargingNear.me. Third-party Python packages retain their own licenses. No third-party package source is bundled.

## Scope

No license in this file creates rights over third-party trademarks. No operator endorsement is implied. The included source and routing facts have not been field-verified by this study.

## Publication exports and checker

The typed `data/i70_sample.parquet` export retains the routing component's ODbL terms. Other typed tables retain their source-analysis terms. The new `validate_dataset.py` publication checker is MIT-licensed under LICENSE-CODE.txt. These are component licenses, not alternatives.
