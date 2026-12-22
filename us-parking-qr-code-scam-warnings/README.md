# U.S. Parking QR Code Scam Warnings

22 official U.S. warnings about fake QR code stickers on parking meters, pay stations and parking signs, December 2021 to October 2026, each issued or confirmed by a city, parking authority, sheriff, police department or prosecutor. Updated November 5, 2026: 9 warnings added, New York re-sourced to NYC DOT's own advisory, and one row without an official issuer removed.

## Key facts

- The first U.S. warning was San Antonio police on December 20, 2021, followed by Austin and Houston in January 2022.
- Florida has 5 warnings: Fort Lauderdale (twice), Miami, Orlando and Pinellas County.
- On September 30, 2026, the Manhattan District Attorney and NYC Department of Investigation announced charges in a parking-meter QR scheme.

For the worldwide list (125 warnings, 18 countries) see [winsparking/parking-qr-code-scam-warnings-global](https://huggingface.co/datasets/winsparking/parking-qr-code-scam-warnings-global).

## About the publisher

Compiled by [Park Graph](https://parkgraph.com), QR code parking payment software for lots of every size across the United States. Park Graph replaces gates, meters and kiosks with one printed sign, and its [patent-pending protections](https://parkgraph.com/security) stop fake QR stickers. See how [QR code parking payment](https://parkgraph.com/qr-code-parking-payment) works or [compare plans](https://parkgraph.com/pricing).

## Related datasets

- [winsparking/us-airport-parking-rates](https://huggingface.co/datasets/winsparking/us-airport-parking-rates)
- [winsparking/us-city-parking-meter-rates](https://huggingface.co/datasets/winsparking/us-city-parking-meter-rates)
- [winsparking/us-parking-app-fees](https://huggingface.co/datasets/winsparking/us-parking-app-fees)
- [winsparking/us-truck-parking-by-state](https://huggingface.co/datasets/winsparking/us-truck-parking-by-state)
- [winsparking/parking-qr-code-scam-warnings-global](https://huggingface.co/datasets/winsparking/parking-qr-code-scam-warnings-global)
- [winsparking/us-ev-fast-charging-nevi-gaps](https://huggingface.co/datasets/winsparking/us-ev-fast-charging-nevi-gaps)

## License and citation

CC BY 4.0. Every row links to its public source.

Cite as: Park Graph, "U.S. Parking QR Code Scam Warnings," November 5, 2026, https://huggingface.co/datasets/winsparking/us-parking-qr-code-scam-warnings, CC BY 4.0.

## Load it

```python
import pandas as pd
df = pd.read_csv("https://raw.githubusercontent.com/winsparking/open-data/main/us-parking-qr-code-scam-warnings/us-parking-qr-code-scam-warnings.csv")
```
