-- =============================================================================
-- 03_transform.sql  |  Staging -> star schema
-- Run after the staging table is loaded. Re-running needs 01_ddl.sql first
-- (it recreates empty target tables) and a reloaded staging table.
-- =============================================================================

INSERT INTO dim_hotel (hotel_name)
SELECT DISTINCT hotel FROM stg_hotel_bookings;

INSERT INTO dim_channel (market_segment, distribution_channel)
SELECT DISTINCT market_segment, distribution_channel FROM stg_hotel_bookings;

INSERT INTO dim_country (country_code)
SELECT DISTINCT country FROM stg_hotel_bookings;

-- Calendar table: 2015-01-01 .. 2017-12-31 (1096 days) covers every arrival date
INSERT INTO dim_date (date_key, full_date, year_num, quarter_num, month_num,
                      month_name, year_month, day_of_week)
SELECT TO_NUMBER(TO_CHAR(d, 'YYYYMMDD')),
       d,
       EXTRACT(YEAR FROM d),
       TO_NUMBER(TO_CHAR(d, 'Q')),
       EXTRACT(MONTH FROM d),
       TRIM(TO_CHAR(d, 'Month', 'NLS_DATE_LANGUAGE=ENGLISH')),
       TO_CHAR(d, 'YYYY-MM'),
       TRIM(TO_CHAR(d, 'Day', 'NLS_DATE_LANGUAGE=ENGLISH'))
FROM (SELECT DATE '2015-01-01' + LEVEL - 1 AS d FROM dual CONNECT BY LEVEL <= 1096);

INSERT INTO fact_bookings (
  booking_id, hotel_key, channel_key, country_key, arrival_date_key,
  is_canceled, lead_time_days, lead_time_bucket, total_nights, total_guests, adr,
  is_zero_night, is_adr_outlier, deposit_type, customer_type, is_repeated_guest,
  previous_cancellations, booking_changes, reservation_status,
  total_of_special_requests, days_in_waiting_list)
SELECT s.booking_id, h.hotel_key, c.channel_key, k.country_key,
       TO_NUMBER(TO_CHAR(TO_DATE(s.arrival_date, 'YYYY-MM-DD'), 'YYYYMMDD')),
       s.is_canceled, s.lead_time, s.lead_time_bucket, s.total_nights, s.total_guests, s.adr,
       s.is_zero_night, s.is_adr_outlier, s.deposit_type, s.customer_type, s.is_repeated_guest,
       s.previous_cancellations, s.booking_changes, s.reservation_status,
       s.total_of_special_requests, s.days_in_waiting_list
FROM stg_hotel_bookings s
JOIN dim_hotel   h ON h.hotel_name = s.hotel
JOIN dim_channel c ON c.market_segment = s.market_segment
                  AND c.distribution_channel = s.distribution_channel
JOIN dim_country k ON k.country_code = s.country;

COMMIT;

-- Sanity check: both numbers must be identical
SELECT (SELECT COUNT(*) FROM stg_hotel_bookings) AS staging_rows,
       (SELECT COUNT(*) FROM fact_bookings)      AS fact_rows
FROM dual;
