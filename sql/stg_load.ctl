LOAD DATA
INFILE '../data/processed/hotel_bookings_clean.csv'
TRUNCATE
INTO TABLE stg_hotel_bookings
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
TRAILING NULLCOLS
(
  booking_id, hotel, is_canceled, lead_time, lead_time_bucket, arrival_date,
  arrival_year, arrival_month_num, arrival_year_month, total_nights, adults,
  children, babies, total_guests, country, market_segment, distribution_channel,
  customer_type, deposit_type, is_repeated_guest, previous_cancellations,
  booking_changes, adr, is_zero_night, is_adr_outlier, reservation_status,
  total_of_special_requests, required_car_parking_spaces, days_in_waiting_list
)
