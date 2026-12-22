# Open data on parking, EV charging, jobsites and streets

Free datasets from [Park Graph](https://parkgraph.com), [ChargingNear.me](https://chargingnear.me), [JOLT Rents](https://joltrents.com) and [Wins Parking](https://winsparking.com). Built from public records and official sources. Every dataset has a method, checks and limits in its README. License: CC BY 4.0 unless the dataset card says otherwise.

## In this repository

| Folder | Question it answers | One finding |
|---|---|---|
| [us-holiday-parking-tickets](us-holiday-parking-tickets) | Do they ticket on Christmas, Thanksgiving or Sundays? | New York City wrote 4,386 tickets on Christmas Day 2025. Cambridge wrote 0 |
| [us-national-park-ev-charging](us-national-park-ev-charging) | Which national parks have EV charging? | 42 of the 63 national parks have no public charging listed |
| [us-concrete-pouring-calendar](us-concrete-pouring-calendar) | When can you pour concrete in your city? | Denver gets 151 cold-free days, May 7 to October 4 |
| [us-pothole-repair-times](us-pothole-repair-times) | How long does a city take to close a pothole report? | 1 day in Austin, 9 in Chicago, 350 in Oakland |

## More datasets on Hugging Face

- [Commercial Vehicle and Work-Truck Street-Parking Rules: 15 U.S. Cities — December 2026](https://huggingface.co/datasets/winsparking/commercial-vehicle-overnight-street-parking-rules)
- [JOLT Jobsite Demand Index (U.S. States, Q3 2026)](https://huggingface.co/datasets/winsparking/us-jobsite-demand-index)
- [JOLT U.S. Data Center Construction Projects (Nov 2026)](https://huggingface.co/datasets/winsparking/us-data-center-construction-projects)
- [Parking QR Code Scam Warnings Worldwide](https://huggingface.co/datasets/winsparking/parking-qr-code-scam-warnings-global)
- [Shipping Container Permit Atlas: 21 Mountain West Jurisdictions — December 2026](https://huggingface.co/datasets/winsparking/shipping-container-permit-atlas)
- [Tesla Megacharger and Heavy-Duty EV Truck Charging Sites (U.S.)](https://huggingface.co/datasets/winsparking/tesla-megachargers-us)
- [Tesla Share of New U.S. DC Fast-Charging Ports by Year](https://huggingface.co/datasets/winsparking/us-ev-tesla-share-new-fast-charging-ports)
- [U.S. Airport Parking Rates (Top 50 Airports)](https://huggingface.co/datasets/winsparking/us-airport-parking-rates)
- [U.S. City Parking Meter Rates (50 Largest Cities)](https://huggingface.co/datasets/winsparking/us-city-parking-meter-rates)
- [U.S. EV Charging by State (Rankings and Monthly Growth)](https://huggingface.co/datasets/winsparking/us-ev-charging-by-state)
- [U.S. EV Fast Charging Open Data (NEVI Check and Highway Gaps)](https://huggingface.co/datasets/winsparking/us-ev-fast-charging-nevi-gaps)
- [U.S. EV Fast-Charging Locations: Distance to the Next Listed Site — December 2026](https://huggingface.co/datasets/winsparking/us-ev-fast-charging-backup-distances)
- [U.S. Parking App Convenience Fees](https://huggingface.co/datasets/winsparking/us-parking-app-fees)
- [U.S. Parking QR Code Scam Warnings](https://huggingface.co/datasets/winsparking/us-parking-qr-code-scam-warnings)
- [U.S. Parking Ticket Fines by City (50 Largest Cities)](https://huggingface.co/datasets/winsparking/us-parking-ticket-fines-by-city)
- [U.S. Public EV Charging Stations](https://huggingface.co/datasets/winsparking/us-public-ev-charging-stations)
- [U.S. Truck Parking Prices: Daily vs. Monthly Rates — December 2026](https://huggingface.co/datasets/winsparking/us-truck-parking-daily-monthly-rates)
- [U.S. Truck Parking by State](https://huggingface.co/datasets/winsparking/us-truck-parking-by-state)

## Data hubs

- Parking: https://parkgraph.com/data
- EV charging: https://chargingnear.me/data
- Containers and jobsites: https://joltrents.com/data/
- Parking lots and streets: https://winsparking.com/data

## Use it

```python
import pandas as pd
url = "https://raw.githubusercontent.com/winsparking/open-data/main/us-holiday-parking-tickets/holiday_summary.csv"
print(pd.read_csv(url).query("holiday == 'Christmas Day'")[["city", "tickets_total", "pct_of_normal"]])
```

Found an error? Open an issue with the row and a source.
