# Loading the clean CSV into `STG_HOTEL_BOOKINGS`

Run `sql/01_ddl.sql` first. Then use **one** of the two options.

## Option A - SQL Developer Import wizard (easiest)

1. In the Connections panel expand **Tables**, right-click `STG_HOTEL_BOOKINGS` -> **Import Data...**
2. Choose `data/processed/hotel_bookings_clean.csv`.
3. Tick **Header**; delimiter `,`; leave everything else default -> Next.
4. Import method: **Insert**. Next -> Next (columns map automatically by header name).
5. Finish. When done, run `SELECT COUNT(*) FROM stg_hotel_bookings;` -
   it must equal the row count printed by `01_clean_data.py`.

## Option B - SQL*Loader (command line)

From the `sql/` folder (edit the connect string):

```
sqlldr userid=hotel_user/YourPassword@//localhost:1521/XEPDB1 control=stg_load.ctl skip=1 log=stg_load.log
```
