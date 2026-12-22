# Methods and original analysis notes

The notes below describe the compiled observations and calculation methods. The current README.md, LICENSE.md, LICENSE-MAP.json and RELEASE.json govern this publication package. Earlier analysis version labels below identify internal source editions; the public observation edition is **2026-12-12**, prepared in package revision **1.0.0**.

# JOLT Shipping Container Permit Atlas

**21 selected jurisdictions. Five states. 25 primary source documents. Checked December 12, 2026.**

This is an actual compiled dataset of published rules. It covers unoccupied storage containers in Colorado, Idaho, Montana, Utah and Wyoming. It does not cover occupied offices, homes or restaurants.

The main finding is that a 160-square-foot box does not establish a uniform permit exemption. Jefferson County, Colorado, publishes a building-permit trigger above 120 square feet. Monticello, Utah, requires a container permit below 200 square feet. Jefferson County, Idaho, requires a placement permit for unoccupied stock containers. Colorado Springs has a temporary construction-container permit even where the regional building policy exempts unheated storage from a building permit.

## Files

| File | Contents |
| --- | --- |
| `atlas.csv` | 21 jurisdiction records, with distinct building, planning/zoning, electrical and fire fields |
| `atlas.json` | Complete structured dataset, sources and scenarios |
| `scenarios.csv` | 63 screening assessments for three fixed use/duration scenarios |
| `scenario_definitions.json` | Physical assumptions and scenario definitions |
| `source_register.csv` | 25 official source URLs, section locators, dates and snapshot hashes |
| `threshold_rules.csv` | Six explicit dimensional comparisons; unknown interior area stays null |
| `fees.csv` | Four labeled fees across three jurisdictions; no total-cost ranking |
| `findings.json` | Reproducible counts and threshold checks |
| `findings.md` | Findings, limits and press-ready facts |
| `press_release.md` | Revised press release based on the completed dataset |
| `methodology.md` | Sampling, evidence and coding rules |
| `data_dictionary.md` | Field and category definitions |
| `build_dataset.py` | Transparent manual coding and export script |
| `calculate.py` | Reproduces counts and numerical comparisons |
| `excluded_sources.json` | North Salt Lake exclusion and reason |
| `LICENSE.md` | License scope for original annotations, analysis, documentation and code; upstream-rights notice |

## License and attribution

To the extent copyright or database rights apply and are held by the publisher, the original compiled annotations, selection and arrangement, analysis and documentation are licensed under **Creative Commons Attribution 4.0 International (CC BY 4.0)**. Original executable code is licensed under the **MIT License**. See [LICENSE.md](LICENSE.md) for the scope and code license text.

The dataset-card license describes the original compilation only. It does not relicense government or code-publisher text, source documents, third-party material, logos or trademarks. Those materials retain their existing legal status and terms. No exclusive rights are claimed in facts or public-domain material. Complete source copies are excluded from public distribution.

Suggested attribution: **JOLT Rents / Wins Parking LLC, JOLT Shipping Container Permit Atlas, version 1.0.0, compiled December 12, 2026.** Link to the public dataset location when available, retain the license reference and indicate changes. Preserve source citations so readers can check the underlying rules.

## Reproduce

Python 3 standard library is sufficient.

```bash
python build_dataset.py
python calculate.py
```

To reproduce counts from the supplied public files, run `python calculate.py`. Private source snapshots are optional for that calculation. If snapshots are present, the script also verifies their SHA-256 hashes. Rebuilding without snapshots leaves the newly built source hashes null; preserve the supplied source register when working from the public package.

`raw/private/` holds complete downloaded pages for internal audit. Do not include that directory in a public package. Public files contain original paraphrases, structured facts and source URLs.

## What the data establishes

It establishes what the retrieved sources said on the review date. A named approval in a row does not promise that an application will be granted. A null field does not mean no permit. A county record does not cover a city inside that county unless the source establishes that authority.

This is a purposive sample. Do not use it to claim the share of Mountain West or U.S. jurisdictions that require permits. Twenty of the 21 rows contain storage-container use or approval rules. Alamosa County is a clearly labeled fee-only row. Offices and residential conversions require separate research.

Version: 1.0.0. Compiled December 12, 2026. Public release and website deployment are not asserted by the files.
