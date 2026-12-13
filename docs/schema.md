# Star schema (ER diagram)

```mermaid
erDiagram
    FACT_BOOKINGS }o--|| DIM_DATE : "arrival_date_key"
    FACT_BOOKINGS }o--|| DIM_HOTEL : "hotel_key"
    FACT_BOOKINGS }o--|| DIM_CHANNEL : "channel_key"
    FACT_BOOKINGS }o--|| DIM_COUNTRY : "country_key"

    FACT_BOOKINGS {
        number booking_id PK
        number hotel_key FK
        number channel_key FK
        number country_key FK
        number arrival_date_key FK
        number is_canceled
        number lead_time_days
        varchar lead_time_bucket
        number total_nights
        number total_guests
        number adr
        number is_zero_night
        number is_adr_outlier
        varchar deposit_type
        varchar customer_type
    }
    DIM_DATE {
        number date_key PK
        date full_date
        number year_num
        number quarter_num
        number month_num
        varchar month_name
        varchar year_month
    }
    DIM_HOTEL {
        number hotel_key PK
        varchar hotel_name
    }
    DIM_CHANNEL {
        number channel_key PK
        varchar market_segment
        varchar distribution_channel
    }
    DIM_COUNTRY {
        number country_key PK
        varchar country_code
    }
```

GitHub renders this diagram automatically. For your report and viva, also export it as an image:
paste the code block into https://mermaid.live and download the PNG into `screenshots/er_diagram.png`.

**Why a star schema?** Each booking is one fact row; descriptive attributes (date, hotel, channel,
country) sit in small dimension tables. This keeps Power BI relationships simple and queries fast.
**Layers:** CSV -> `STG_HOTEL_BOOKINGS` (staging, raw load) -> star schema -> views -> Power BI.
