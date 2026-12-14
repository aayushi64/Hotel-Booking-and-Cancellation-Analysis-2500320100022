# Final Project Report

## Abstract

This project analyzes hotel booking cancellation patterns using the Hotel Booking Demand dataset. Python was used for data cleaning, exploratory analysis, and KPI generation, while Power BI and Streamlit were used for interactive reporting and exploration. The project identifies major cancellation drivers, high-risk booking profiles, and estimated revenue exposure.

## Problem Statement

Hotel booking cancellations can lead to revenue loss and inefficient room utilization. Hotels need to understand the factors associated with cancellations and identify booking patterns linked to higher cancellation risk.

## Objectives

1. Calculate overall hotel booking cancellation rate.
2. Identify booking attributes and segments associated with cancellations.
3. Estimate revenue at risk due to cancellations.
4. Build interactive dashboards for data exploration and decision-making.

## Dataset Description

- **Source:** Hotel Booking Demand Dataset (Kaggle)
- **Original Records:** 119,390
- **Clean Records:** 87,203 (29 columns)

## Data Cleaning and Quality

Cleaning activities performed in `python/01_clean_data.py`:

| Issue | Action |
| :--- | :--- |
| Exact Duplicate Records | Checked before dropping `agent` and `company`, then removed; dropped rows archived to `data/processed/removed_rows.csv` |
| Missing Country | Filled with `"Unknown"` (rows retained) |
| Missing Children | Replaced with `0` |
| Administrative Columns (`agent`, `company`) | Dropped after duplicate check; missing values counted independently without double-counting |
| Invalid Bookings (Zero Guests) | Removed and archived to `data/processed/removed_rows.csv` |
| Negative ADR | Removed and archived to `data/processed/removed_rows.csv` |
| Market Segment Hygiene | `"Undefined"` (2 bookings) excluded from market segment comparisons |
| Zero-Night Stays | Flagged (`is_zero_night`) and retained for cancellation rate analysis; excluded from night/revenue KPIs |
| ADR Outliers | Flagged (`is_adr_outlier`) and retained for cancellation rate analysis; excluded from price/revenue KPIs |

## System Architecture

```text
Raw Dataset
     |
     v
Python Cleaning & Analysis
     |
     v
Clean Dataset & Outputs
     |
     +---- Power BI Dashboard
     |
     +---- Streamlit Dashboard
```

## Star Schema

The project defines a star-schema model with:

- `FACT_BOOKINGS`
- `DIM_DATE`
- `DIM_HOTEL`
- `DIM_CHANNEL`
- `DIM_COUNTRY`

## Python Implementation

Major scripts:

- `python/01_clean_data.py`
- `python/02_analysis.py`

## Power BI Dashboard

The Power BI report loads the cleaned dataset into a flat table structure for interactive exploration across pages such as:

1. Executive Overview
2. Cancellation Analysis
3. Revenue Analysis
4. Customer Behaviour

## Streamlit Dashboard

Interactive dashboard with:

- KPI monitoring
- Hotel filter
- Deposit type and segment analysis
- Cancellation trend exploration

## Results

| KPI | Value |
| :--- | ---: |
| Total Clean Bookings | 87,203 |
| Overall Cancellation Rate | 27.53% |
| Revenue at Risk | 11,408,703.25 |
| Headline Driver (`Non Refund`) | 94.70% (n = 1,038) |
| Lead-Time Comparison | `365+ days` (564 bookings) nearly tied with `181–365 days` |

## Insights and Recommendations

- Deposit type is the headline cancellation driver, with `Non Refund` bookings recording a **94.70%** cancellation rate (**n = 1,038**).
- The `365+ days` bucket contains **564** bookings and is nearly tied with `181–365 days` in cancellation rate.
- The `"Undefined"` market segment (2 bookings) is excluded from market segment comparisons.
- August 2017 recorded the highest monthly cancellation rate at **36.72%**, while November 2015 recorded the lowest at **14.59%**.
- A high-risk booking profile was observed for `181–365 days` lead time, `Non Refund` deposit type, and `Groups` market segment (**98.43%** cancellation rate across **255** bookings).

## Testing and Validation

Automated validation checks (`T01–T09`) in `tests/test_pipeline.py` were executed against the cleaned dataset and analytical outputs (`outputs/test_results.csv`), covering:

- Clean row and column count verification (`87,203` rows, `29` columns)
- Duplicate and missing-value handling checks
- ADR and guest validation checks
- Analytical output and KPI consistency checks

## Limitations

- The dataset covers two hotels in Portugal (July 2015 – August 2017) and may not generalize to other regions or periods.
- Findings represent statistical associations rather than causation.
- While `reservation_status_date` is present in the raw dataset, this analysis evaluates cancellations by **arrival month** (`arrival_year_month`).
- Estimated revenue exposure (`11,408,703.25`, calculated as `ADR × total_nights` for canceled bookings excluding zero-night stays and flagged ADR outliers) represents potential exposure rather than confirmed financial loss.

## Future Scope

- Machine learning cancellation probability modeling.
- Revenue exposure forecasting.
- Booking and customer segment profiling.
- Continuous dashboard monitoring with updated datasets.

## Conclusion

The project successfully identified key cancellation drivers—led by `Non Refund` bookings—alongside seasonal trends, lead-time patterns, and estimated revenue exposure to support informed hotel reservation and revenue management decisions.

## References

- Antonio, N., de Almeida, A., & Nunes, L. (2019). Hotel Booking Demand Datasets. *Data in Brief, 22*, 41–49.
- Hotel Booking Demand Dataset (Kaggle).
- Power BI Documentation.
- Python Pandas Documentation.