# Project Explanation and Summary

## One-paragraph summary (use as abstract)
This project analyses hotel booking cancellations using the public Hotel Booking Demand dataset.
Raw data is cleaned in **Python (pandas)**, stored in an **Oracle** star schema, queried with SQL
(joins, aggregation, window functions) and presented in a **Power BI** dashboard. The same cancellation
figures are calculated in all three tools and reconciled, so the numbers can be trusted. The dashboard
shows cancellation rate by month, hotel, channel and lead time, and describes the high-risk booking profile.

## How it works (plain-language walkthrough)
1. **Raw CSV** - one row per booking (about 119k rows).
2. **Python cleaning** - removes duplicates and impossible rows, fills missing values, adds helpful columns
   (nights, lead-time bucket, arrival date) and logs everything it changed.
3. **Oracle** - the clean CSV goes into a staging table, then into a star schema: one fact table of bookings and
   four dimension tables (date, hotel, channel, country). SQL queries and views calculate the KPIs.
4. **Reconciliation** - monthly counts from Python and Oracle are compared automatically; Power BI cards are
   compared with the SQL totals by hand.
5. **Power BI** - four dashboard pages: overview, drivers of cancellation, high-risk profile, data quality.

## Key design decisions (be ready to explain each)
| Decision | Why |
|---|---|
| Drop exact duplicate rows | They inflate counts; identical in every column |
| Drop zero-guest and negative-ADR rows | Impossible values, not real bookings |
| Keep zero-night stays and ADR outliers but flag them | They are real bookings for cancellation rates, but would distort revenue and stay-length |
| Missing country -> "Unknown" | Dropping rows would bias country results |
| Star schema, not one wide table | Simple relationships in Power BI, standard industry practice |
| Staging table first | Keeps raw load separate from transformation; easy to re-run |
| No-shows counted as cancelled | The source data marks them `is_canceled = 1` |

## Likely viva / interview questions
1. **What is a star schema and why did you use one?** Fact table plus dimension tables; easier joins, faster queries, clean Power BI model.
2. **How do you know your numbers are right?** Same KPI computed in Python, Oracle and Power BI; monthly counts reconciled with `03_reconcile.py` (all PASS).
3. **Why keep zero-night stays?** They are genuine bookings (often same-day cancellations); excluded only from night-based and revenue KPIs.
4. **What does a window function do in your project?** `LAG` for month-over-month change, running `SUM` for cumulative cancellations, `RANK` for countries.
5. **What is the main limitation?** Two Portuguese hotels, 2015-2017; association is not causation.
6. **What would you do next?** Build a prediction model for cancellation risk, or automate the pipeline.
7. **Why not load the CSV directly into Power BI?** The brief requires the dashboard on top of Oracle, and the database gives a single reusable source of truth.

## What I learned (edit in your own words)
*Write 3-4 sentences on skills gained: data cleaning decisions, SQL modelling, reconciliation, dashboard design.*
