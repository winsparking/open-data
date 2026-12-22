# Methods and original analysis notes

The notes below describe the compiled observations and calculation methods. The current README.md, LICENSE.md, LICENSE-MAP.json and RELEASE.json govern this publication package. Earlier analysis version labels below identify internal source editions; the public observation edition is **2026-12-12**, prepared in package revision **1.0.0**.

# Commercial Vehicle Overnight Street Parking Rules

**15 cities. 12 states. Sources reviewed December 12, 2026.**

This completed dataset compares public-street parking restrictions that affect work trucks, commercial vans and fleets near residential property. It records the stated rule, vehicle definition, time period, threshold, exception, geographic scope and source. It does not classify a specific vehicle or parcel.

The finding is the difference between definitions. A single national answer to “Can I park my work truck on my street?” loses facts needed to answer the question. Houston's published guidance includes business signage. Seattle uses width. Denver uses empty weight. Other cities use weight rating, actual/gross weight, registered weight or carrying capacity. These measures must remain separate.

## What is included

| File | Contents |
|---|---|
| `commercial_vehicle_street_rules.csv` / `.json` | Fifteen city records; JSON arrays in CSV cells, native arrays in JSON |
| `thresholds.csv` / `.json` | One row per extracted quantitative threshold, including exemptions and secondary rules |
| `source_register.csv` / `.json` | Primary source URL, section, edition if displayed, review date and retrieval notes |
| `findings.json` | Counts computed by the export script; no national estimates |
| `schema.json` | Types and field warnings |
| `METHODOLOGY.md` | Sampling, coding decisions, conflicts and scope |
| `website_content.md` | Ready-to-edit page copy and city comparison |
| `press_release.md` | Completed release draft using actual collected findings |

Cities: Boston, Charlotte, Chicago, Denver, Fort Worth, Houston, Minneapolis, New York, Philadelphia, Portland, San Diego, San Francisco, San Jose, Seattle and Virginia Beach.

The `train` split is a Hugging Face loading convention. It does not imply the records are suitable as legal decision training labels. Each CSV has an explicit configuration so different schemas are not loaded together by mistake.

## Scope and interpretation

This is a purposive comparison of cities with accessible, relevant rules. It is not a random sample, a city ranking or an estimate of how often American work trucks are banned. All fifteen were selected for useful, documented comparisons; no “15 out of 15 cities ban work trucks” claim is supported.

The geography is public streets and rights-of-way. Driveways, private lots, HOA covenants, leases, zoning approval for a commercial yard, loading permits, street signs and temporary emergency rules require separate checks. “Not assessed” means no conclusion was reached. It does not mean unrestricted.

Threshold rows include exceptions. Chicago's less-than-8,000-lb row concerns an exception/permit pathway. Philadelphia's half-ton row concerns an exception. They must not be treated as prohibition thresholds. San Diego's oversized definition joins length and height with **AND**; San Francisco joins them with **OR**. The text fields retain that distinction.

This version provides source-linked factual research, not a determination that a named vehicle may park at a given address. The official municipality and current posted rules remain the places to confirm a planned parking use.

## How to reproduce

Run `python build_dataset.py` from this directory. The script contains the manually coded observations and source register. It validates city/state counts, source links, operators and key weight-basis distinctions, then regenerates CSV, JSON, findings and schema. No API key or paid data is required to reproduce the exports.

The script reproduces the published analysis. It does not automatically re-interpret changed laws. To refresh, read each linked primary source, update the observation and review date, log the change, then run the script. A download receipt or search retrieval note records how this version was checked. Failed direct requests were not treated as source content.

## Rights and publication

The public bundle contains original factual coding and concise paraphrases, with links to municipal sources. It does not redistribute complete third-party websites or PDFs. Source documents retain their applicable rights. Private working captures are excluded from the public bundle.

For this publication package, original compilation, annotations, analysis and documentation are licensed CC BY 4.0; original executable code is MIT. See LICENSE.md and LICENSE-CODE.txt. Third-party source material retains its rights.

Suggested repository name: `winsparking/commercial-vehicle-overnight-street-parking-rules`.

Suggested website: place the table and downloads on `/fleet-parking`, with a permanent research subpage if desired. Keep the original dataset URL and versioned DOI consistent when publishing to Hugging Face and Zenodo. Neither destination was created by this research task.
