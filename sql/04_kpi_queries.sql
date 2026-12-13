-- =============================================================================
-- 04_kpi_queries.sql  |  KPI queries (joins, GROUP BY, window functions)
-- Cancellation rate = cancelled bookings / total bookings x 100
-- (cancelled = is_canceled = 1, which includes no-shows)
-- =============================================================================

-- Q1  Overall cancellation rate
SELECT COUNT(*)                                   AS total_bookings,
       SUM(is_canceled)                           AS cancelled_bookings,
       ROUND(100 * SUM(is_canceled) / COUNT(*), 2) AS cancellation_rate_pct
FROM fact_bookings;

-- Q2  By hotel
SELECT h.hotel_name,
       COUNT(*)           AS total_bookings,
       SUM(f.is_canceled) AS cancelled_bookings,
       ROUND(100 * SUM(f.is_canceled) / COUNT(*), 2) AS cancellation_rate_pct
FROM fact_bookings f
JOIN dim_hotel h ON h.hotel_key = f.hotel_key
GROUP BY h.hotel_name
ORDER BY cancellation_rate_pct DESC;

-- Q3  By arrival month  (export this one for python/03_reconcile.py -> outputs/sql_monthly_cancellation.csv)
SELECT d.year_month,
       COUNT(*)           AS total_bookings,
       SUM(f.is_canceled) AS cancelled_bookings,
       ROUND(100 * SUM(f.is_canceled) / COUNT(*), 2) AS cancellation_rate_pct
FROM fact_bookings f
JOIN dim_date d ON d.date_key = f.arrival_date_key
GROUP BY d.year_month
ORDER BY d.year_month;

-- Q4  By channel (market segment)
SELECT c.market_segment,
       COUNT(*)           AS total_bookings,
       SUM(f.is_canceled) AS cancelled_bookings,
       ROUND(100 * SUM(f.is_canceled) / COUNT(*), 2) AS cancellation_rate_pct
FROM fact_bookings f
JOIN dim_channel c ON c.channel_key = f.channel_key
GROUP BY c.market_segment
ORDER BY cancellation_rate_pct DESC;

-- Q5  By lead-time bucket (in natural order)
SELECT lead_time_bucket,
       COUNT(*)           AS total_bookings,
       SUM(is_canceled)   AS cancelled_bookings,
       ROUND(100 * SUM(is_canceled) / COUNT(*), 2) AS cancellation_rate_pct
FROM fact_bookings
GROUP BY lead_time_bucket
ORDER BY CASE lead_time_bucket
           WHEN '0-7 days'     THEN 1 WHEN '8-30 days'    THEN 2
           WHEN '31-90 days'   THEN 3 WHEN '91-180 days'  THEN 4
           WHEN '181-365 days' THEN 5 ELSE 6 END;

-- Q6  By deposit type
SELECT deposit_type,
       COUNT(*)         AS total_bookings,
       SUM(is_canceled) AS cancelled_bookings,
       ROUND(100 * SUM(is_canceled) / COUNT(*), 2) AS cancellation_rate_pct
FROM fact_bookings
GROUP BY deposit_type
ORDER BY cancellation_rate_pct DESC;

-- Q7  Month-over-month change in cancellation rate (window function LAG)
WITH monthly AS (
  SELECT d.year_month,
         COUNT(*) AS total_bookings,
         ROUND(100 * SUM(f.is_canceled) / COUNT(*), 2) AS cancellation_rate_pct
  FROM fact_bookings f
  JOIN dim_date d ON d.date_key = f.arrival_date_key
  GROUP BY d.year_month
)
SELECT year_month, total_bookings, cancellation_rate_pct,
       cancellation_rate_pct - LAG(cancellation_rate_pct) OVER (ORDER BY year_month) AS change_vs_prev_month
FROM monthly
ORDER BY year_month;

-- Q8  Running (cumulative) cancelled bookings (window function SUM OVER)
WITH monthly AS (
  SELECT d.year_month, SUM(f.is_canceled) AS cancelled_bookings
  FROM fact_bookings f
  JOIN dim_date d ON d.date_key = f.arrival_date_key
  GROUP BY d.year_month
)
SELECT year_month, cancelled_bookings,
       SUM(cancelled_bookings) OVER (ORDER BY year_month) AS cumulative_cancelled
FROM monthly
ORDER BY year_month;

-- Q9  Countries ranked by cancellation rate (only countries with >= 500 bookings)
SELECT * FROM (
  SELECT k.country_code,
         COUNT(*) AS total_bookings,
         ROUND(100 * SUM(f.is_canceled) / COUNT(*), 2) AS cancellation_rate_pct,
         RANK() OVER (ORDER BY SUM(f.is_canceled) / COUNT(*) DESC) AS risk_rank
  FROM fact_bookings f
  JOIN dim_country k ON k.country_key = f.country_key
  GROUP BY k.country_code
  HAVING COUNT(*) >= 500
)
WHERE risk_rank <= 10
ORDER BY risk_rank;

-- Q10 High-risk booking profile: lead time x deposit x channel (>= 200 bookings)
SELECT f.lead_time_bucket, f.deposit_type, c.market_segment,
       COUNT(*) AS total_bookings,
       ROUND(100 * SUM(f.is_canceled) / COUNT(*), 2) AS cancellation_rate_pct
FROM fact_bookings f
JOIN dim_channel c ON c.channel_key = f.channel_key
GROUP BY f.lead_time_bucket, f.deposit_type, c.market_segment
HAVING COUNT(*) >= 200
ORDER BY cancellation_rate_pct DESC
FETCH FIRST 10 ROWS ONLY;

-- Q11 Estimated revenue at risk (cancelled bookings; valid nights and normal ADR only)
SELECT ROUND(SUM(adr * total_nights), 0) AS revenue_at_risk
FROM fact_bookings
WHERE is_canceled = 1 AND is_zero_night = 0 AND is_adr_outlier = 0;

-- Q12 Hand-check helper: pick ONE month and count it yourself in Excel/Python
SELECT COUNT(*) AS total_bookings, SUM(is_canceled) AS cancelled_bookings
FROM fact_bookings f
JOIN dim_date d ON d.date_key = f.arrival_date_key
WHERE d.year_month = '2016-08';
