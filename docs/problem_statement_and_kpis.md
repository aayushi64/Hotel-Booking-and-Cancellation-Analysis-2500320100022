# Problem Statement and KPI Definitions

## Problem statement

City and resort hotels lose money when guests cancel, because the room often stays empty or has to be
resold at short notice. In the public "Hotel Booking Demand" dataset (two hotels in Portugal, about
119,000 bookings), a large share of bookings end in cancellation. This project cleans the data,
stores it in an Oracle star schema, and builds a Power BI dashboard that answers:

1. How often are bookings cancelled overall, and how does this change by month, hotel and channel?
2. How does booking lead time relate to cancellation?
3. Which type of booking is most likely to be cancelled (the **high-risk booking profile**)?
4. How much revenue is potentially at risk from cancellations?

## Scope

- In scope: Python cleaning and checks, Oracle schema and SQL, Power BI dashboard, documentation.
- Out of scope: machine-learning prediction (this is a descriptive analytics project).

## KPI definitions

| KPI | Definition | Where computed |
|---|---|---|
| Total Bookings | Number of rows in the cleaned booking table | Python, SQL, DAX |
| Cancelled Bookings | Bookings with `is_canceled = 1` (includes no-shows, as in the source data) | Python, SQL, DAX |
| Cancellation Rate % | Cancelled Bookings / Total Bookings x 100 | Python, SQL, DAX |
| Avg Lead Time (days) | Mean days between booking date and arrival date | Python, SQL, DAX |
| Avg Nights per Stay | Mean of (weekend + week nights), excluding zero-night stays | Python, DAX |
| Avg ADR (completed stays) | Mean average daily rate of non-cancelled bookings, excluding ADR outliers | DAX |
| Revenue at Risk | Sum of ADR x nights over cancelled bookings, excluding zero-night stays and ADR outliers | Python, SQL, DAX |

Lead-time buckets: 0-7, 8-30, 31-90, 91-180, 181-365, 365+ days.
Cancellation month = month of the **arrival date** (not the date the cancellation was made).

## Acceptance criteria (from the project brief) and how this project meets them

| Criterion | How it is met |
|---|---|
| Cancellation rate by month, channel and lead time correct | Python, Oracle and Power BI results reconciled (`outputs/reconciliation_result.csv`) |
| High-risk booking profile described | SQL Q10, Power BI page 3, written up in `docs/insights_summary.md` |
| Key test cases: zero-night stays, missing country, duplicate bookings | Rules R3, R2a, R7a in `docs/data_quality_report.md`; checks in `sql/06_reconciliation.sql` |
