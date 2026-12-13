-- =============================================================================
-- 05_views.sql  |  Views used by Power BI
-- =============================================================================

CREATE OR REPLACE VIEW vw_booking_detail AS
SELECT f.booking_id, h.hotel_name, d.full_date AS arrival_date, d.year_num, d.quarter_num,
       d.month_num, d.month_name, d.year_month,
       c.market_segment, c.distribution_channel, k.country_code,
       f.is_canceled, f.lead_time_days, f.lead_time_bucket, f.total_nights, f.total_guests,
       f.adr, f.is_zero_night, f.is_adr_outlier, f.deposit_type, f.customer_type,
       f.is_repeated_guest, f.previous_cancellations, f.booking_changes,
       f.reservation_status, f.total_of_special_requests, f.days_in_waiting_list
FROM fact_bookings f
JOIN dim_hotel   h ON h.hotel_key   = f.hotel_key
JOIN dim_channel c ON c.channel_key = f.channel_key
JOIN dim_country k ON k.country_key = f.country_key
JOIN dim_date    d ON d.date_key    = f.arrival_date_key;

CREATE OR REPLACE VIEW vw_monthly_cancellation AS
SELECT d.year_month, d.year_num, d.month_num,
       COUNT(*) AS total_bookings,
       SUM(f.is_canceled) AS cancelled_bookings,
       ROUND(100 * SUM(f.is_canceled) / COUNT(*), 2) AS cancellation_rate_pct
FROM fact_bookings f JOIN dim_date d ON d.date_key = f.arrival_date_key
GROUP BY d.year_month, d.year_num, d.month_num;

CREATE OR REPLACE VIEW vw_channel_cancellation AS
SELECT c.market_segment,
       COUNT(*) AS total_bookings,
       SUM(f.is_canceled) AS cancelled_bookings,
       ROUND(100 * SUM(f.is_canceled) / COUNT(*), 2) AS cancellation_rate_pct
FROM fact_bookings f JOIN dim_channel c ON c.channel_key = f.channel_key
GROUP BY c.market_segment;

CREATE OR REPLACE VIEW vw_leadtime_cancellation AS
SELECT lead_time_bucket,
       COUNT(*) AS total_bookings,
       SUM(is_canceled) AS cancelled_bookings,
       ROUND(100 * SUM(is_canceled) / COUNT(*), 2) AS cancellation_rate_pct
FROM fact_bookings
GROUP BY lead_time_bucket;

CREATE OR REPLACE VIEW vw_high_risk_profile AS
SELECT f.lead_time_bucket, f.deposit_type, c.market_segment,
       COUNT(*) AS total_bookings,
       ROUND(100 * SUM(f.is_canceled) / COUNT(*), 2) AS cancellation_rate_pct
FROM fact_bookings f JOIN dim_channel c ON c.channel_key = f.channel_key
GROUP BY f.lead_time_bucket, f.deposit_type, c.market_segment
HAVING COUNT(*) >= 200;
