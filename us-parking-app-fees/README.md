# U.S. Parking App Convenience Fees

Per-session fees drivers pay to use pay-by-phone parking apps (ParkMobile, PayByPhone, Passport, Flowbird, Park Smarter and city-branded apps), in 312 U.S. places across 43 states and DC. 314 rows, 301 with a published fee. Sources are the providers' own help pages and city pages, checked November 5, 2026.

## Key facts

- Median fee: $0.35 per session. Most common: $0.35 (108 places), then $0.45 (56) and $0.30 (30).
- Highest flat fee: $0.70 in Anchorage, AK. Nevada City, CA charges $0.75 on sessions under $5 and 15% above that.
- Lowest among large cities: Portland, OR $0.10 and Boston $0.15.
- No driver fee in 15 places, including Seattle and Miami (the city covers it) and Tulsa (waived).
- How you pay changes the fee: Chicago waives its $0.35 fee for 2 hours or more; Austin charges $0.40, or $0.30 with a wallet.

Conflicts between a provider page and a city page are flagged in `fee_notes`.

## Columns

`city`, `state`, `provider`, `app_name`, `per_session_fee_usd`, `fee_notes`, `membership_option`, `membership_price_usd`, `source_url`, `source_type`, `checked_date`.

## About the publisher

Compiled by [Park Graph](https://parkgraph.com), QR code parking payment software for lots of every size across the United States. Park Graph replaces gates, meters and kiosks with one printed sign, and its [patent-pending protections](https://parkgraph.com/security) stop fake QR stickers. See how [QR code parking payment](https://parkgraph.com/qr-code-parking-payment) works or [compare plans](https://parkgraph.com/pricing).

## Related datasets

- [winsparking/us-airport-parking-rates](https://huggingface.co/datasets/winsparking/us-airport-parking-rates)
- [winsparking/us-city-parking-meter-rates](https://huggingface.co/datasets/winsparking/us-city-parking-meter-rates)
- [winsparking/us-truck-parking-by-state](https://huggingface.co/datasets/winsparking/us-truck-parking-by-state)
- [winsparking/parking-qr-code-scam-warnings-global](https://huggingface.co/datasets/winsparking/parking-qr-code-scam-warnings-global)
- [winsparking/us-ev-fast-charging-nevi-gaps](https://huggingface.co/datasets/winsparking/us-ev-fast-charging-nevi-gaps)

## License and citation

CC BY 4.0. Every row links to its public source.

Cite as: Park Graph, "U.S. Parking App Convenience Fees," November 5, 2026, https://huggingface.co/datasets/winsparking/us-parking-app-fees, CC BY 4.0.

## Load it

```python
import pandas as pd
df = pd.read_csv("https://raw.githubusercontent.com/winsparking/open-data/main/us-parking-app-fees/us-parking-app-fees.csv")
```
