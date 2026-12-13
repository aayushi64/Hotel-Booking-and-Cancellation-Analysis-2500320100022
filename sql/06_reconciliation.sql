-- =============================================================================
-- 06_reconciliation.sql  |  Row counts and data-quality tests (expected result in comments)
-- =============================================================================

-- T1  Row counts across layers: staging = fact = vw_booking_detail = clean CSV
SELECT (SELECT COUNT(*) FROM stg_hotel_bookings) AS staging_rows,
       (SELECT COUNT(*) FROM fact_bookings)      AS fact_rows,
       (SELECT COUNT(*) FROM vw_booking_detail)  AS view_rows
FROM dual;                                                     -- all three equal

-- T2  Staging rows that did not reach the fact table
SELECT COUNT(*) AS lost_rows
FROM stg_hotel_bookings s
LEFT JOIN fact_bookings f ON f.booking_id = s.booking_id
WHERE f.booking_id IS NULL;                                    -- 0

-- T3  Booking IDs are unique
SELECT COUNT(*) - COUNT(DISTINCT booking_id) AS duplicate_ids
FROM fact_bookings;                                            -- 0

-- T4  Cancelled total agrees between staging and fact
SELECT (SELECT SUM(is_canceled) FROM stg_hotel_bookings) AS stg_cancelled,
       (SELECT SUM(is_canceled) FROM fact_bookings)      AS fact_cancelled
FROM dual;                                                     -- equal

-- T5  Invalid values that must not exist after cleaning
SELECT SUM(CASE WHEN adr < 0 THEN 1 ELSE 0 END)          AS negative_adr,        -- 0
       SUM(CASE WHEN total_guests = 0 THEN 1 ELSE 0 END) AS zero_guest_rows,     -- 0
       SUM(CASE WHEN lead_time_days < 0 THEN 1 ELSE 0 END) AS negative_lead_time -- 0
FROM fact_bookings;

-- T6  Test cases from the project brief (counts should match outputs/data_quality_log.csv)
SELECT SUM(is_zero_night)  AS zero_night_stays,        -- = rule R7a
       SUM(is_adr_outlier) AS adr_outliers,            -- = rule R7b
       (SELECT COUNT(*) FROM fact_bookings f JOIN dim_country k ON k.country_key = f.country_key
        WHERE k.country_code = 'Unknown') AS unknown_country_rows
FROM fact_bookings;

-- T7  Cancellation rate must be between 0 and 100
SELECT ROUND(100 * SUM(is_canceled) / COUNT(*), 2) AS overall_rate_pct FROM fact_bookings;
