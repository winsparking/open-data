# Data dictionary

## Jurisdiction records

| Field | Meaning |
| --- | --- |
| `jurisdiction_id` | Stable identifier; includes state where needed |
| `jurisdiction`, `state`, `jurisdiction_type` | Name, USPS state abbreviation and city/town/county |
| `jurisdiction_scope` | Authority boundary; county rows do not imply coverage of incorporated cities |
| `source_ids` | Keys joining to `source_register.csv` |
| `rule_summary` | Original paraphrase of the reviewed storage-container rule |
| `building_permit_rule` | Building approval or explicit uncertainty |
| `planning_zoning_rule` | Placement, zoning, site-plan, temporary-use or conditional-use rule |
| `electrical_rule` | Express utility rule if observed; otherwise scope limitation |
| `fire_rule` | Observed fire-related restriction or unresolved approval status |
| `duration_rule` | Original units and trigger; includes extension/removal distinctions |
| `size_rule` | Published dimensions, thresholds or unknown status |
| `other_conditions` | Selected siting, quantity, appearance or contract requirements |
| `known_fees` | Observed fee entries with amounts, type and limited scope |
| `uncertainty` | Conflict, incomplete evidence or unresolved applicability |
| `residential_construction_lease_required_explicit` | True only for an observed express lease-only rule. False means no such rule coded, not that ownership is allowed. |
| `checked_date` | Date sources were retrieved/reviewed |
| `verification` | Published-source audit; no agency or parcel confirmation |

CSV list/dictionary cells are JSON strings. JSON exports preserve their native structure. A null source date means the relevant date was not established. An empty fee list means no fee was captured, not zero dollars.

## Scenario assessments

| Category | Meaning |
| --- | --- |
| `approval_documented` | A named approval requirement or route is supported for at least the stated, qualified scenario. It is not a granted permit. |
| `specific_exemption_documented` | A source expressly exempts one chapter or approval layer. Other duties remain unresolved. |
| `conditions_documented` | Applicable conditions are stated, but a complete permit route is not established. |
| `use_or_duration_restricted` | The reviewed rule restricts the use or the scenario exceeds its base duration. Exceptions/other routes are not assumed. |
| `scope_limited` | Source concerns a narrower use, zone or approval than the full scenario. |
| `unresolved` | Evidence is insufficient or contradictory for the requested scenario. |

Categories are editorial screening codes. Do not publish their counts as permit rates, ease-of-permitting scores or a jurisdiction ranking.

## Source register

Each entry gives `source_id`, title, authority, URL, section locator, `source_rule_date`, a date-meaning note, `checked_date` and `snapshot_sha256`. The hash refers to the privately retained retrieved text, not the remote HTML/PDF byte stream. Source pages can change after the review date.

## Numeric comparisons

`threshold_rules.csv` stores a question, scenario value, comparison operator, threshold, original unit, source ID and limitation. `criterion_met` in the calculated output answers only that question. It never answers “is this container approved?” A null scenario measurement produces a null result.
