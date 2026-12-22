# JOLT U.S. Data Center Construction Projects

Where are data centers being built in the U.S.? This dataset is the data behind the JOLT data center construction map: 77 U.S. data center projects in 29 states with 43,403 MW of planned power. Sixteen are under construction, one is in site work and sixty are operating.

Texas leads with 14 projects and 8,934 MW. The largest project under construction is OpenAI Stargate New Mexico at 2,450 MW. The largest on the map is Microsoft Fairwater Wisconsin, operating at 2,715 MW.

## What is in it

One row per project campus, with its stage, planned power, developer, location and a dated source link for every fact.

## Columns

- `slug`
- `name`
- `url`
- `state`
- `state_name`
- `city`
- `county`
- `latitude`
- `longitude`
- `location_precision`
- `location_source_url`
- `stage`
- `stage_date`
- `stage_source_name`
- `stage_source_url`
- `developer`
- `developer_source_url`
- `developer_source_date`
- `tenant`
- `tenant_source_url`
- `tenant_source_date`
- `planned_mw`
- `planned_mw_source_url`
- `planned_mw_source_date`
- `announced_investment_usd`
- `announced_investment_usd_source_url`
- `announced_investment_usd_source_date`
- `epoch_capital_cost_estimate_usd`
- `epoch_capital_cost_estimate_usd_source_url`
- `epoch_capital_cost_estimate_usd_source_date`
- `acres`
- `acres_source_url`
- `acres_source_date`
- `buildings`
- `buildings_source_url`
- `buildings_source_date`
- `general_contractor`
- `general_contractor_source_url`
- `general_contractor_source_date`
- `utility_or_energy_company`
- `utility_or_energy_company_source_url`
- `utility_or_energy_company_source_date`
- `last_changed`

Each fact column has matching `_source_url` and `_source_date` columns. `location_precision` says whether coordinates are at address or county level.

## Source and method

Counts are as of Nov. 19, 2026. The newest dated record is Nov. 5, 2026. Records start from Epoch AI's open data on AI data centers (https://epoch.ai/data/ai-data-centers), used under CC BY 4.0, U.S. sites only, and add company releases, state economic development releases, county planning and permit records and utility filings. The map covers projects with a public, dated source. It does not count every data center building in the country.

## Cite as

JOLT. "U.S. Data Center Construction Projects." Nov. 19, 2026. https://joltrents.com/data-centers/map/

## License

CC BY 4.0. Credit JOLT (https://joltrents.com/data-centers/map/) and Epoch AI.

## Links

- Data center construction map: https://joltrents.com/data-centers/map/
- New data center projects: https://joltrents.com/data-centers/new/
- Data centers under construction by state: https://joltrents.com/data-centers/under-construction-by-state/
- Press release: https://joltrents.com/press/data-center-construction-map/
- Original CSV: https://joltrents.com/data/data-center-projects.csv

## Load it

```python
import pandas as pd
df = pd.read_csv("https://raw.githubusercontent.com/winsparking/open-data/main/us-data-center-construction-projects/data-center-projects.csv")
```
