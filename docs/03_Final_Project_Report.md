# Final Project Report

## Abstract

This project analyzes hotel booking cancellation patterns using the Hotel Booking Demand dataset. Python was used for data cleaning and KPI generation, SQL was used for analytical queries, and Power BI and Streamlit were used for dashboard development. The project identifies major cancellation drivers, high-risk booking profiles, and revenue impact.

## Problem Statement

Hotel booking cancellations can lead to revenue loss and inefficient room utilization. Hotels need to understand the factors responsible for cancellations and identify booking patterns associated with higher cancellation risk.

## Objectives

1. Calculate overall hotel booking cancellation rate.
2. Identify factors influencing cancellations.
3. Estimate revenue at risk due to cancellations.
4. Build dashboards for business decision-making.

## Dataset Description

Source: Hotel Booking Demand Dataset (Kaggle)

Original Records: 119,390

Clean Records: 87,203

## Data Cleaning and Quality

Cleaning activities performed:

| Issue | Action |
|---------|---------|
| Missing Country | Filled with "Unknown" |
| Missing Children | Replaced with 0 |
| Duplicate Records | Removed |
| Negative ADR | Removed |
| Invalid Bookings | Removed |
| Outliers | Flagged |
| Zero-Night Stays | Flagged |

## System Architecture

```text
Raw Dataset
     |
     v
Python Cleaning
     |
     v
Clean Dataset
     |
     +---- SQL Analysis
     |
     +---- Power BI Dashboard
     |
     +---- Streamlit Dashboard
```

## Star Schema

The project uses a star-schema model with:

- FACT_BOOKINGS
- DIM_DATE
- DIM_HOTEL
- DIM_CHANNEL
- DIM_COUNTRY

## Python Implementation

Major scripts:

- 01_clean_data.py
- 02_analysis.py
- 03_reconcile.py

## SQL Implementation

Major scripts:

- 01_ddl.sql
- 03_transform.sql
- 04_kpi_queries.sql
- 05_views.sql
- 06_reconciliation.sql

## Power BI Dashboard

Pages:

1. Executive Overview
2. Cancellation Analysis
3. Revenue Analysis
4. Customer Behaviour

## Streamlit Dashboard

Interactive dashboard with:

- KPI monitoring
- Hotel filter
- Deposit type analysis
- Cancellation analysis

## Results

| KPI | Value |
|------|------|
| Total Bookings | 87,203 |
| Cancellation Rate | 27.53% |
| Revenue At Risk | 11,408,703 |
| Highest-Risk Lead Time Bucket | 365+ Days (40.78%) |
| Highest-Risk Deposit Type | Non Refund (94.70%) |

## Insights and Recommendations

- Long lead-time bookings have higher cancellation risk.
- Non Refund bookings showed the highest cancellation rates.
- August 2017 recorded the highest cancellation percentage.
- Hotels should monitor bookings with long lead times and high-risk customer profiles.

## Testing and Validation

Validation performed:

- Duplicate record checks
- Missing value checks
- ADR validation
- Guest validation
- Dataset loading verification

All implemented tests passed successfully.

## Limitations

- Dataset contains only two Portuguese hotels.
- Analysis identifies correlation, not causation.
- Cancellation date is unavailable.

## Future Scope

- Machine learning cancellation prediction.
- Revenue forecasting.
- Customer segmentation.
- Real-time dashboard deployment.

## Conclusion

The project successfully identified major cancellation drivers, revenue-at-risk areas, and high-risk booking profiles. The generated insights can support better hotel revenue management and booking strategies.

## References

- Hotel Booking Demand Dataset (Kaggle)
- Data in Brief Journal
- Power BI Documentation
- Python Pandas Documentation