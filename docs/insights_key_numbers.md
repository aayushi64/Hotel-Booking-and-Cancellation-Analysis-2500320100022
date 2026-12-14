# Key Analytical Numbers & Tidied Insights

## Core KPIs
- **Clean Bookings:** 87,229
- **Cancelled Bookings:** 24,009
- **Overall Cancellation Rate:** 27.52%
- **Revenue at Risk:** 11,409,804.95 (`ADR × total_nights` for canceled bookings, excluding zero-night stays and flagged ADR outliers)

## Headline Insights
- **Headline Driver — Deposit Type (`Non Refund`):** Deposit type is the headline cancellation driver, with `Non Refund` bookings recording a **94.70%** cancellation rate across **n = 1,038** bookings.
- **Lead-Time Nuance (`365+ days` vs `181-365 days`):** The `365+ days` bucket contains only **564** bookings (**40.78%** cancellation rate) and is nearly tied with `181-365 days` (**39.69%** across **11,192** bookings).
- **Market Segment Hygiene:** The `"Undefined"` segment (2 bookings) is excluded from market segment analysis so segment comparisons reflect substantive channels.
- **Peak Monthly Cancellation Rate:** **2017-08** had the highest monthly cancellation rate at **36.74%**.

## Exported CSV Tables (`outputs/`)
- `outputs/python_monthly_cancellation.csv`
- `outputs/python_leadtime_cancellation.csv`
- `outputs/python_market_segment_cancellation.csv`
- `outputs/python_channel_cancellation.csv`
- `outputs/python_country_cancellation.csv`
- `outputs/python_deposit_cancellation.csv`
- `outputs/python_high_risk_profiles.csv`
