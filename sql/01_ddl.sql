-- =============================================================================
-- 01_ddl.sql  |  Hotel Booking and Cancellation Analysis  |  Oracle 12c+ (XE 21c is fine)
-- Creates the staging table and the star schema (4 dimensions + 1 fact).
-- Safe to re-run: existing project tables are dropped first.
-- =============================================================================

BEGIN
  FOR t IN (SELECT table_name FROM user_tables
            WHERE table_name IN ('FACT_BOOKINGS','DIM_DATE','DIM_HOTEL',
                                 'DIM_CHANNEL','DIM_COUNTRY','STG_HOTEL_BOOKINGS')) LOOP
    EXECUTE IMMEDIATE 'DROP TABLE ' || t.table_name || ' CASCADE CONSTRAINTS PURGE';
  END LOOP;
END;
/

-- ---------- Staging: one column per column of hotel_bookings_clean.csv ----------
CREATE TABLE stg_hotel_bookings (
  booking_id                  NUMBER,
  hotel                       VARCHAR2(30),
  is_canceled                 NUMBER(1),
  lead_time                   NUMBER,
  lead_time_bucket            VARCHAR2(20),
  arrival_date                VARCHAR2(10),      -- kept as text; converted in 03_transform.sql
  arrival_year                NUMBER(4),
  arrival_month_num           NUMBER(2),
  arrival_year_month          VARCHAR2(7),
  total_nights                NUMBER,
  adults                      NUMBER,
  children                    NUMBER,
  babies                      NUMBER,
  total_guests                NUMBER,
  country                     VARCHAR2(10),
  market_segment              VARCHAR2(30),
  distribution_channel        VARCHAR2(30),
  customer_type               VARCHAR2(30),
  deposit_type                VARCHAR2(30),
  is_repeated_guest           NUMBER(1),
  previous_cancellations      NUMBER,
  booking_changes             NUMBER,
  adr                         NUMBER(10,2),
  is_zero_night               NUMBER(1),
  is_adr_outlier              NUMBER(1),
  reservation_status          VARCHAR2(20),
  total_of_special_requests   NUMBER,
  required_car_parking_spaces NUMBER,
  days_in_waiting_list        NUMBER
);

-- ---------- Dimensions ----------
CREATE TABLE dim_hotel (
  hotel_key   NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  hotel_name  VARCHAR2(30) NOT NULL UNIQUE
);

CREATE TABLE dim_channel (
  channel_key           NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  market_segment        VARCHAR2(30) NOT NULL,
  distribution_channel  VARCHAR2(30) NOT NULL,
  CONSTRAINT uq_channel UNIQUE (market_segment, distribution_channel)
);

CREATE TABLE dim_country (
  country_key   NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  country_code  VARCHAR2(10) NOT NULL UNIQUE
);

CREATE TABLE dim_date (
  date_key     NUMBER(8) PRIMARY KEY,            -- YYYYMMDD
  full_date    DATE NOT NULL,
  year_num     NUMBER(4) NOT NULL,
  quarter_num  NUMBER(1) NOT NULL,
  month_num    NUMBER(2) NOT NULL,
  month_name   VARCHAR2(10) NOT NULL,
  year_month   VARCHAR2(7) NOT NULL,             -- e.g. 2016-08
  day_of_week  VARCHAR2(10) NOT NULL
);

-- ---------- Fact: one row per booking ----------
CREATE TABLE fact_bookings (
  booking_id                  NUMBER PRIMARY KEY,
  hotel_key                   NUMBER NOT NULL REFERENCES dim_hotel(hotel_key),
  channel_key                 NUMBER NOT NULL REFERENCES dim_channel(channel_key),
  country_key                 NUMBER NOT NULL REFERENCES dim_country(country_key),
  arrival_date_key            NUMBER(8) NOT NULL REFERENCES dim_date(date_key),
  is_canceled                 NUMBER(1) NOT NULL CHECK (is_canceled IN (0,1)),
  lead_time_days              NUMBER NOT NULL CHECK (lead_time_days >= 0),
  lead_time_bucket            VARCHAR2(20) NOT NULL,
  total_nights                NUMBER NOT NULL,
  total_guests                NUMBER NOT NULL CHECK (total_guests > 0),
  adr                         NUMBER(10,2) NOT NULL CHECK (adr >= 0),
  is_zero_night               NUMBER(1) NOT NULL,
  is_adr_outlier              NUMBER(1) NOT NULL,
  deposit_type                VARCHAR2(30),
  customer_type               VARCHAR2(30),
  is_repeated_guest           NUMBER(1),
  previous_cancellations      NUMBER,
  booking_changes             NUMBER,
  reservation_status          VARCHAR2(20),
  total_of_special_requests   NUMBER,
  days_in_waiting_list        NUMBER
);

CREATE INDEX ix_fact_date    ON fact_bookings(arrival_date_key);
CREATE INDEX ix_fact_channel ON fact_bookings(channel_key);
CREATE INDEX ix_fact_country ON fact_bookings(country_key);
