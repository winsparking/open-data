# JOLT Jobsite Demand Index: U.S. States, Q3 2026

Ranks all 50 states and DC from 0 to 100 on where construction demand is rising. Virginia ranks first at 91.0: 10,235 housing units permitted in Q3 2026, up 43.8% from Q3 2025, with 634 data centers under construction or announced.

Nationally, the 50 states and DC permitted 362,233 housing units from July through September 2026, up 2.4% from 353,593 a year earlier.

## Score

Score = 50% housing-permit volume percentile + 25% year-over-year change percentile + 25% data-center pipeline percentile.

## Sources

- U.S. Census Bureau Building Permits Survey, monthly state files for July–September 2026 and July–September 2025, as first published.
- Data centers: Aterio counts, March 2026, as published by Visual Capitalist.

Each row also lists JOLT's posted jobsite office rent and delivery terms for that state as of the date shown.

- Index page: https://joltrents.com/jobsite-demand-index/
- Press release: https://joltrents.com/press/jobsite-demand-index-q3/
- Container delivery cost by state: https://joltrents.com/delivery-cost-by-state/

## Cite as

JOLT (2026). JOLT Jobsite Demand Index, Q3 2026. https://joltrents.com/jobsite-demand-index/. License: CC BY 4.0.

## Load it

```python
import pandas as pd
df = pd.read_csv("https://raw.githubusercontent.com/winsparking/open-data/main/us-jobsite-demand-index/jobsite-demand-index-q3-2026.csv")
```
