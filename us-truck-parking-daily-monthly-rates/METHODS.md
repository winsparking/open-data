# Methods and original analysis notes

The notes below describe the compiled observations and calculation methods. The current README.md, LICENSE.md, LICENSE-MAP.json and RELEASE.json govern this publication package. Earlier analysis version labels below identify internal source editions; the public observation edition is **2026-12-12**, prepared in package revision **1.0.0**.

# Daily vs Monthly Truck Parking: Matched Posted Rates

**Park Graph. Edition 2.0.0. Source pages checked December 12, 2026.**

**189 of 272 reviewed truck-and-trailer listing cards (69.5%) displayed a monthly base rate below 14 times their own daily base rate.** The matched sample spans 49 states. Its median advertised monthly rate was **$200**; its median advertised daily rate was **$15**. The median first whole day at which monthly was strictly cheaper than repeated daily charges was **12 days**.

These are original calculations from an unweighted, nonrandom sample of public listing cards on one marketplace, **Truck Parking Club**. They are not national average rates, fee-inclusive quotes, paid transactions, or a claim that monthly is always the least expensive option. The platform selected the cards that appeared on each state page.

## Intended publication page

The full study belongs directly on **https://parkgraph.com/data/truck-parking-daily-vs-monthly-rates**, with the source-linked table visible in HTML. Use the anchor `#truck-parking-cost-study` for the data section. Keep the site's owner/listing conversion path beside the study; the source listings are not represented as Park Graph inventory.

The exact requested URL could not be reached through this research environment. The returned HTTP 503 came from an Envoy upstream-connection layer. This is not proof of an origin-site outage. A live URL check is a publication step. No deployment, public dataset upload or DOI is claimed.

## Sampling and scope

The collection frame was fixed at all 50 U.S. state pages under `https://truckparkingclub.com/us/`. The complete server-rendered featured-card section was recorded once from each page. Most pages displayed eight cards; Alaska displayed seven, Hawaii one and Vermont three. The source review contains **387 unique advertised listing URLs**, of which **333** displayed positive daily and monthly prices.

The headline sample includes **272 cards whose titles explicitly name truck-and-trailer parking and whose same card displays both rates**. It excludes bobtail/box-truck-only cards, trailer-only or unclear vehicle labels, missing rate pairs, and two titles whose required trailer detachment makes the combined-rig product uncertain. Hawaii's only featured card described bobtail/box-truck parking, so Hawaii is absent from the headline subset. This does not mean Hawaii has no truck parking.

The unit is a **listing card**. Each URL was unique. Normalized state/city/address slugs were also unique. That check does not prove distinct legal parcels or eliminate every possible co-located listing. Actual state was read from the card's city/state label and cross-checked against the listing URL, rather than assigned solely from the collection page. Nine title/card city labels differ; both labels and a conflict flag are retained. The display city follows the title where it can be parsed. Neither label is presented as a field-verified jurisdiction.

The vehicle class is the title's stated class. No vehicle selector or checkout was completed. The source cards did not expose a `from` price qualifier. Their full booking rules, exact monthly billing period, renewals, taxes, platform fees, discounts, date-specific availability and sleeping permission were not established. Conditions visible in titles are retained; no absence of a warning is interpreted as permission.

## Calculation

For each eligible card, let **D** be its displayed daily base rate and **M** its displayed monthly base rate.

- The headline test is **M < 14 × D**.
- The first whole day monthly costs no more than repeated daily charges is **ceil(M / D)**.
- The first whole day monthly is strictly cheaper is **floor(M / D) + 1**.

Equality is not a saving. The published median of 12 is the median of the individual strict-crossover days. It is **not** `$200 / $15`, and it is not a promise about every listing. Decimal arithmetic is used for the comparisons. Displayed ratios are rounded to six decimals only after the exact comparison.

Weekly rates are retained for **259** headline cards. The headline compares monthly with repeated daily rates; it does not claim monthly beats weekly pricing or every possible combination of bookings. Monthly duration is whatever the operator's contract specifies, which was not verified. No 30-day length is assigned to a month. A separate `thirty_daily_charges_usd` field is just 30 daily charges.

## Counterexamples and visible conditions

The study retains contrary results. The Tie Siding, Wyoming card advertised **$15 per day and $455 per month**. Thirty daily charges total **$450**, below the listed monthly amount. The first strictly cheaper integer threshold is 31 daily charges; that threshold must not be turned into a guarantee about a calendar month.

At Rich Square, North Carolina, the displayed rates were **$20 daily and $100 monthly**. Monthly equals five daily charges and becomes strictly lower at six. At Fairplay, Colorado, **$12 daily and $120 monthly** produce equality at ten and a strict crossover at eleven. These examples were compared with the original rate cells and independent web-source reads.

Two forced-detachment titles were excluded: Pueblo, Colorado, whose title required a dropped trailer; and Dundee, Oregon, whose title required the trailer to be dropped and the truck parked separately. Other visible restrictions—including no sleeping, no idling or restricted access—remain flags. The dataset is a price-card study, not an overnight-rest authorization guide.

## Source checks

All 50 live public state-page responses were HTTP 200. Their URLs, inspection timestamps, observed card counts and SHA-256 page hashes are in the source register. Full pages are retained privately for verification, not redistributed. Search-engine snapshots can show a different featured-card selection from the live response; the frozen direct HTML is the edition's source.

Two separate extraction methods were compared across **all 387 cards**. One read the card text and price/unit patterns. The other read the individual price-cell elements. Daily, weekly and monthly values agreed for all cards. This checks extraction consistency, not the seller's checkout price or whether the parking exists as described.

## Reproduce

Run `python calculate.py` in this folder. Python's standard library is sufficient. It validates records and references, recomputes all comparisons, and exports the CSVs, derived JSON, state sample table and findings. No network or private archive is needed for this calculation.

`collect_rates.py` and `build_public.py` document how this edition was acquired and coded. Those two scripts use `lxml` and the private HTML audit. Running collection later produces a different dated snapshot; it is not reproduction of this edition. Raw page text, customer reviews and complete third-party pages must stay outside the public package.

## Main files

| File | Contents |
| --- | --- |
| `matched_truck_and_trailer_rates.csv` and `.json` | 272 matched cards, derived comparisons, source links and conditions |
| `truck_parking_rates.json` | Canonical 387-card source-coded dataset and metadata |
| `truck_parking_rates.csv` | Full 387-card export with derived comparisons |
| `excluded_listings.csv` | All 115 excluded cards and explicit reasons |
| `source_register.csv` and `.json` | 50 first-party state-page sources |
| `sample_by_state.csv` | Descriptive sample counts and medians; not state-market estimates |
| `findings.json` | Reproducible headline counts and input hashes |
| `data_dictionary.csv` | Field definitions and units |
| `qa_extraction_checks.json` | 387 independent extraction-consistency checks |
| `calculate.py` | Offline public recalculation |
| `press_release.md` | Draft based on completed findings |

## Citation and rights

Suggested citation: **Park Graph. Daily vs Monthly Truck Parking: Matched Posted Rates. Edition 2.0.0, checked December 12, 2026. Original analysis of selected Truck Parking Club public rate cards.** Add the actual website URL and repository identifier after publication.

CC BY 4.0 applies only to Park Graph's original compilation, annotations, calculations and documentation to the extent applicable rights are held. Original executable code uses MIT. Source facts are attributed to Truck Parking Club; its page text, images, reviews and marks retain their own rights. No partnership, endorsement or representation of these listings as Park Graph inventory is implied. See `LICENSE.md`.
