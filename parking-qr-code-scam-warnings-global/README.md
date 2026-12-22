# Parking QR Code Scam Warnings Worldwide

125 official warnings about fake QR code stickers on parking meters, pay stations and parking signs, from 18 countries, December 2021 to October 2026. A scanned fake sticker sends drivers to a look-alike payment page, so the driver pays the scammer instead of the lot. Every row comes from a city, council, police force, parking authority or national fraud agency, with a link to the source. Snapshot as of November 5, 2026.

## Key facts

- 125 warnings in 18 countries: United Kingdom 48, United States 22, Canada 10, Germany 10, Ireland 6, Switzerland 5, Belgium 5.
- 119 of 125 (95%) date from 2024 to 2026. 2025 had the most, with 53.
- The earliest is San Antonio police on December 20, 2021. The first U.K. warning is the Isle of Wight on November 2, 2022; mainland Europe follows with Amsterdam on May 22, 2024.
- 17 cities issued more than one warning. Dortmund and Hartlepool issued 3 each.
- 34 warnings (27%) name a police force.

## Columns

`warning_date` (YYYY-MM-DD), `city`, `state_or_region`, `country`, `issuing_agency`, `location_type`, `source_name`, `source_url`.

Treat counts as a minimum, not a full census. To add a warning, open a discussion with the source link.

## About the publisher

Compiled by [Park Graph](https://parkgraph.com), QR code parking payment software for lots of every size across the United States. Park Graph replaces gates, meters and kiosks with one printed sign, and its [patent-pending protections](https://parkgraph.com/security) stop fake QR stickers. See how [QR code parking payment](https://parkgraph.com/qr-code-parking-payment) works or [compare plans](https://parkgraph.com/pricing).

## Related datasets

- [winsparking/us-airport-parking-rates](https://huggingface.co/datasets/winsparking/us-airport-parking-rates)
- [winsparking/us-city-parking-meter-rates](https://huggingface.co/datasets/winsparking/us-city-parking-meter-rates)
- [winsparking/us-parking-app-fees](https://huggingface.co/datasets/winsparking/us-parking-app-fees)
- [winsparking/us-truck-parking-by-state](https://huggingface.co/datasets/winsparking/us-truck-parking-by-state)
- [winsparking/us-ev-fast-charging-nevi-gaps](https://huggingface.co/datasets/winsparking/us-ev-fast-charging-nevi-gaps)

## License and citation

CC BY 4.0. Every row links to its public source.

Cite as: Park Graph, "Parking QR Code Scam Warnings Worldwide," November 5, 2026, https://huggingface.co/datasets/winsparking/parking-qr-code-scam-warnings-global, CC BY 4.0.

## Load it

```python
import pandas as pd
df = pd.read_csv("https://raw.githubusercontent.com/winsparking/open-data/main/parking-qr-code-scam-warnings-global/parking-qr-code-scam-warnings-global.csv")
```
