# U.S. City Parking Meter Rates: the 50 Largest Cities

On-street parking meter rates, time limits, enforcement hours, Sunday enforcement, pay-by-app provider and app fees for the 50 largest U.S. cities (Census Vintage 2024), read from official city and city parking authority pages. Checked November 5, 2026. Blank cells mean the city doesn't publish that figure.

## Key facts

- Most expensive downtown rate: Chicago's Loop, $7.00 an hour. The highest published maximum is Los Angeles at $8.50 an hour.
- Cheapest downtown rate: $1.00 an hour in El Paso, Detroit, Albuquerque and Omaha.
- Median downtown rate: $2.00 an hour across the 26 cities that publish one.
- 8 of 32 cities with a known Sunday policy charge on Sundays: Chicago, Phoenix, Portland, Sacramento, Colorado Springs, Virginia Beach, Long Beach and Oakland.
- 8 cities use demand-based pricing: Los Angeles, Dallas, San Francisco, Seattle, Washington DC, Baltimore, Kansas City and Oakland.
- 19 cities publish no single rate, most saying rates are posted on the meter.

## Columns

`city`, `state`, `population_rank`, `downtown_hourly_rate_usd`, `min_hourly_rate_usd`, `max_hourly_rate_usd`, `demand_based_pricing`, `max_time_limit_hours`, `enforcement_hours`, `enforced_sundays`, `pay_by_app_provider`, `app_convenience_fee_usd`, `source_url`, `checked_date`.

## About the publisher

Compiled by [Park Graph](https://parkgraph.com), QR code parking payment software for lots of every size across the United States. Park Graph replaces gates, meters and kiosks with one printed sign, and its [patent-pending protections](https://parkgraph.com/security) stop fake QR stickers. See how [QR code parking payment](https://parkgraph.com/qr-code-parking-payment) works or [compare plans](https://parkgraph.com/pricing).

## Related datasets

- [winsparking/us-airport-parking-rates](https://huggingface.co/datasets/winsparking/us-airport-parking-rates)
- [winsparking/us-parking-app-fees](https://huggingface.co/datasets/winsparking/us-parking-app-fees)
- [winsparking/us-truck-parking-by-state](https://huggingface.co/datasets/winsparking/us-truck-parking-by-state)
- [winsparking/parking-qr-code-scam-warnings-global](https://huggingface.co/datasets/winsparking/parking-qr-code-scam-warnings-global)
- [winsparking/us-ev-fast-charging-nevi-gaps](https://huggingface.co/datasets/winsparking/us-ev-fast-charging-nevi-gaps)

## License and citation

CC BY 4.0. Every row links to its public source.

Cite as: Park Graph, "U.S. City Parking Meter Rates: the 50 Largest Cities," November 5, 2026, https://huggingface.co/datasets/winsparking/us-city-parking-meter-rates, CC BY 4.0.

## Load it

```python
import pandas as pd
df = pd.read_csv("https://raw.githubusercontent.com/winsparking/open-data/main/us-city-parking-meter-rates/us-city-parking-meter-rates.csv")
```
