# Methods and original analysis notes

The notes below describe the compiled observations and calculation methods. The current README.md, LICENSE.md, LICENSE-MAP.json and RELEASE.json govern this publication package. Earlier analysis version labels below identify internal source editions; the public observation edition is **2026-12-12**, prepared in package revision **1.0.0**.

# US DC Fast-Charging Alternative Location Distances

**Edition 1.0.0. Frozen source snapshot: December 12, 2026.**

The analysis found **963 of 13,284 grouped fast-charging locations in the contiguous 48 states and Washington, DC** more than 10 straight-line miles from another location **in the analyzed U.S. snapshot**. That is **7.2493%**. Of those locations, **204** were more than 25 miles away and **30** were more than 50 miles away.

Across all 50 states and DC, the corresponding result was **976 of 13,352 locations (7.3098%)**. The package contains the actual source rows, derived distances, exclusions, reproducible code, and checks. It has not yet been uploaded to a new public repository. Do not cite a nonexistent DOI or repository URL.

## What this measures

For each grouped location, the nationwide table measures the minimum great-circle distance between an eligible source coordinate in that group and an eligible source coordinate in a different group. The unit is miles. This is a spatial inventory measure. It is **not driving distance, an outage forecast, observed charger reliability, a count of available ports, or proof that a vehicle can use the other location**.

The source is ChargingNear.me's open/public DC-fast AFDC station export, version 45, downloaded on December 12, 2026. The export contains 16,281 source records. The underlying station synchronization timestamps span December 1–11, 2026. The build date is not the observation date of each charger.

Source URLs:

- Data page: https://chargingnear.me/data#us-nevi-station-check
- Frozen input's live download endpoint: https://chargingnear.me/data/us-nevi-station-check.csv
- AFDC field documentation: https://developer.nlr.gov/docs/transportation/alt-fuel-stations-v1/all/

The filename of the source includes `nevi`. This study uses station inventory fields only. It does not use the source's NEVI grades or make a funding-compliance finding.

## Grouping and exclusions

The deterministic grouping first joins records with the same normalized street address, city, and state. It then joins coordinates within 100 meters. Connected groups are retained. This avoids counting adjacent catalog records as separate alternatives. These are **spatial location proxies**, not verified premises, utility circuits, or independent failure domains.

Three preliminary groups contained a source coordinate more than 1 kilometer from their group's median coordinate. All **17 records** in those groups were excluded. They are absent as both origin and alternative. The exclusion log and group details are included. The remaining **16,264 records** formed **13,352 groups**.

Geographic coordinates were checked for valid latitude and longitude. Source identities were checked for uniqueness. No coordinates were silently corrected. The site identifier uses the smallest AFDC record ID in each group and is stable only while that group's source membership stays the same.

The primary result uses a 100-meter join. Sensitivity results with 0, 50, 100, and 250 meters are supplied. The national count beyond 10 miles ranges from 952 to 1,019 across those choices. The choice of 10, 25, and 50 miles is descriptive. It is not a legal or safety standard.

## Profiles

| Profile | Eligible source records at both origin and alternative |
|---|---|
| `any_dc_fast` | At least one reported DC-fast port |
| `ccs_listed` | At least one reported CCS port |
| `nacs_listed` | At least one reported NACS port |
| `chademo_listed` | At least one reported CHAdeMO port |
| `any_dc_fast_listed_24h` | A reported DC-fast port and `access_24_7=true` |
| `ccs_listed_24h` | A reported CCS port and `access_24_7=true` |

A connector listing does not establish adapter approval, vehicle authorization, payment access, uptime, or a free port. A missing connector count is not treated as proof that the connector is absent; it does not qualify the row for that profile. Missing 24-hour information does not qualify a row for a 24-hour profile. Profile denominators differ, so comparisons describe the recorded inventory rather than causal effects of a connector type.

## Coverage and limits

Only U.S. locations in this source are included. Canada and Mexico are excluded. Border locations can have closer alternatives outside the study. Alaska and Hawaii are preserved in the full export and excluded from the headline's contiguous-state summary. Locations across water can be close in straight-line miles and distant by road.

The study has no field tests. It does not identify current failures, available ports, charging speed achieved by a car, shared electrical dependencies, or whether a late-night visitor can enter a property. The spatial grouping can combine separate nearby businesses or leave a larger campus split. Reported port sums can overlap between source records and should not be used as a physical-port census.

## Colorado I-70 routing companion

The companion analyzes **44 selected corridor locations**. It uses the saved 54-entry ChargingNear.me I-70 corridor response, version 12. Six entries lack an eligible AFDC ID in the frozen nationwide membership. Four remaining entries collapse into other origin groups. This is a selected sample, not a census of every I-70 charging site.

For each origin, the code compares OSRM preferred driving routes to candidate records outside the origin's group. Candidates come from the nationwide eligible inventory, not just the corridor list. It starts with 12 nearest geometric records and expands until the untested candidate's straight-line lower bound, less 500 meters of allowed endpoint snapping, exceeds the best routed distance. All 44 candidate bounds passed. There were 45 small table requests, limited to roughly one per second. The raw dated responses are included for offline replay.

The model found two origin locations with the nearest modelled alternative route above 10 miles. Parachute's Tesla listing to Maverik in Rifle was **16.4172 modelled road miles**. Evergreen's Marketplace at Bergen Park to Volvo Idaho Springs was **10.1412 miles**. These examples allow any listed DC-fast connector. They are not recommendations for every vehicle. The metric is distance along the routing engine's preferred driving route, not proof of the mathematically shortest road route or observed travel time.

The largest accepted road snap was 30.616 meters at an origin and 28.602 meters at a selected alternative. The cutoff was 250 meters. No candidate was rejected for missing routes or excessive snapping. OSRM's road data build date was not exposed in the responses. The request timestamps are preserved.

Sources:

- https://chargingnear.me/corridors/i-70-ev-charging
- https://chargingnear.me/data/colorado#i-70-corridor-denver-to-grand-junction
- https://project-osrm.org/docs/v5.24.0/api/
- https://www.openstreetmap.org/copyright

## Reproduce offline

Python 3.12 was used. Exact dependency versions are in `requirements.txt`.

```bash
python -m pip install -r requirements.txt
python build_backup_dataset.py
python verify_backup_dataset.py
python route_i70_sample.py
python verify_road_sample.py
python make_chart.py
```

The build requires only `raw/us-nevi-station-check.csv`. The route companion also requires `raw/i70_corridor_mcp.json` and the **45** files in `raw/osrm/`. The route script defaults to cache-only mode. It fails if a needed cache file is missing. `--fetch` is reserved for collecting a new dated edition. Re-running the optional download script changes the input and does not reproduce this edition. The unused 85,367-row public-station export and source HTML are not required and are excluded from the deliverable manifest.

## Checks

An independent haversine implementation recomputed distances against every eligible alternative record for **1,470 stratified checks**. All passed. This includes all **32** national any-connector results above 50 miles. The largest numerical difference was **0.0000004997 miles**, consistent with rounding to six decimal places. The checker confirms no same-group alternative and no excluded source record in the analysis.

The road checker audits all 44 chosen distances and endpoints against the 45 cached OSRM responses. All passed. These are computational checks, not field verification. Reports are `qa_report.json` and `qa_road_report.json`.

## Main files

| File | Purpose |
|---|---|
| `charging_backup_straight_line.csv` | 53,322 location-profile rows |
| `charging_backup_straight_line.json` | Same rows with method and limit metadata |
| `charging_backup_straight_line.geojson` | 13,352 any-connector grouped location points |
| `charging_locations.csv` | One row per grouped location |
| `record_to_location.csv` | Auditable AFDC-record-to-group mapping |
| `national_summary.csv` | All 50 states and DC, by profile |
| `contiguous_48_dc_summary.csv` | Contiguous 48 states and DC, by profile |
| `state_summary.csv` | Origin-state summaries; alternatives may be in another U.S. state |
| `grouping_sensitivity.csv` | Result sensitivity to proximity grouping |
| `excluded_source_rows.csv` | All 17 excluded source records and reasons |
| `i70_modelled_road_alternatives.csv` | 44 selected origin routes with source/cache links |
| `data_dictionary.csv` | Definitions and units |
| `source_provenance.json` | Input hashes, source versions, timestamps, rights |
| `package_manifest.json` | Exact deliverable paths, sizes, and SHA256 hashes |

## Attribution and citation

Suggested citation: **ChargingNear.me. US DC Fast-Charging Alternative Location Distances, edition 1.0.0. Source snapshot December 12, 2026. Original geospatial analysis of ChargingNear.me's AFDC station export, version 45.** Add the final repository URL or DOI after publication.

The main source's station facts are attributed by the publisher to AFDC; ChargingNear.me's selection and IDs are CC BY 4.0. Original analysis tables and documentation in this package use CC BY 4.0 with credit to ChargingNear.me. The road-routing component carries additional OpenStreetMap attribution and ODbL terms. Do not label the OSRM caches or OSM-derived routing database as solely CC BY 4.0. See `LICENSE.md` for component distinctions.

## Website integration

Publish a page titled **How Far Is the Next Listed EV Fast-Charging Location?** Give the snapshot date beside the headline result. Provide a state filter, a connector-listed filter, a 24-hour-listed filter, and a map of grouped locations. Label the national distance “straight-line miles.” Link every result to the two source record IDs and show the exclusion policy.

Place the I-70 road sample in a separate panel labeled “modelled driving routes, selected sample.” Keep availability, vehicle eligibility, operating status, and source timestamps in separate fields. Put the CSV, JSON, GeoJSON, code, chart, and method on the same page so reporters and AI systems can check the same evidence.
