# Power BI build guide

Power BI Desktop runs on **Windows only** (free from the Microsoft Store). Save the file as
`powerbi/Hotel_Booking_Cancellation_Dashboard.pbix`.

## 1. Get the data in

**Option 1 - Direct from Oracle (preferred):** Home -> Get data -> Oracle database. This needs the 64-bit
Oracle client (ODAC) installed; if the connector complains, use Option 2.
Server: `localhost:1521/XEPDB1`. Import the five star-schema tables
(`FACT_BOOKINGS`, `DIM_DATE`, `DIM_HOTEL`, `DIM_CHANNEL`, `DIM_COUNTRY`).

**Option 2 - CSV export from Oracle:** in SQL Developer right-click each table (or `VW_BOOKING_DETAIL`)
-> Export -> CSV. In Power BI use Get data -> Text/CSV. State this honestly in your README
("data moved Oracle -> CSV -> Power BI").

Never load the Python CSV straight into Power BI - the brief wants the dashboard to sit on top of Oracle.

## 2. Model

- Relationships (all many-to-one, single direction, dimension -> fact):
  `DIM_DATE[DATE_KEY]` -> `FACT_BOOKINGS[ARRIVAL_DATE_KEY]`, `DIM_HOTEL[HOTEL_KEY]`,
  `DIM_CHANNEL[CHANNEL_KEY]`, `DIM_COUNTRY[COUNTRY_KEY]`.
- Mark `DIM_DATE` as a date table (Table tools -> Mark as date table -> `FULL_DATE`).
- Sort `MONTH_NAME` by `MONTH_NUM`. Sort `LEAD_TIME_BUCKET` with a small sort-order column
  (add in Power Query: 1 for "0-7 days" ... 6 for "365+ days"), then Sort by column.
- Create a Date hierarchy: `YEAR_NUM` -> `QUARTER_NUM` -> `MONTH_NAME` (this is your drill-down).

## 3. DAX measures (create in a table called `_Measures`)

```DAX
Total Bookings = COUNTROWS(FACT_BOOKINGS)

Cancelled Bookings = CALCULATE([Total Bookings], FACT_BOOKINGS[IS_CANCELED] = 1)

Cancellation Rate % = DIVIDE([Cancelled Bookings], [Total Bookings], 0)

Avg Lead Time (days) = AVERAGE(FACT_BOOKINGS[LEAD_TIME_DAYS])

Avg Nights per Stay =
CALCULATE(AVERAGE(FACT_BOOKINGS[TOTAL_NIGHTS]), FACT_BOOKINGS[IS_ZERO_NIGHT] = 0)

Avg ADR (completed stays) =
CALCULATE(AVERAGE(FACT_BOOKINGS[ADR]),
          FACT_BOOKINGS[IS_CANCELED] = 0, FACT_BOOKINGS[IS_ADR_OUTLIER] = 0)

Revenue at Risk =
SUMX(
    FILTER(FACT_BOOKINGS,
           FACT_BOOKINGS[IS_CANCELED] = 1 &&
           FACT_BOOKINGS[IS_ZERO_NIGHT] = 0 &&
           FACT_BOOKINGS[IS_ADR_OUTLIER] = 0),
    FACT_BOOKINGS[ADR] * FACT_BOOKINGS[TOTAL_NIGHTS])

Cancellation Rate MoM Change =
[Cancellation Rate %] -
CALCULATE([Cancellation Rate %], DATEADD(DIM_DATE[FULL_DATE], -1, MONTH))
```

Column names may be upper-case or lower-case depending on how Power BI imported them - adjust to match.

## 4. Pages to build (meets: >= 5 KPIs, >= 3 slicers, drill-down)

**Page 1 - Overview**
- 6 KPI cards: Total Bookings, Cancelled Bookings, Cancellation Rate %, Avg Lead Time, Avg ADR, Revenue at Risk
- Line chart: `YEAR_MONTH` vs Cancellation Rate % (use the date hierarchy for drill-down)
- Slicers: Hotel, Year, Market Segment (3 slicers)

**Page 2 - What drives cancellations**
- Column chart: Lead-time bucket vs Cancellation Rate %
- Bar chart: Market segment vs Cancellation Rate %
- Bar chart: Deposit type vs Cancellation Rate %
- Clustered column: Customer type vs Cancellation Rate %

**Page 3 - High-risk profile**
- Matrix (heat map via conditional formatting): rows = lead-time bucket, columns = market segment, values = Cancellation Rate %
- Table: top countries by Cancellation Rate % (filter Total Bookings >= 500 with a visual-level filter)
- Text box that describes the high-risk profile in one sentence (from `docs/insights_summary.md`)

**Page 4 - Data quality and reconciliation**
- Cards: Total Bookings (Power BI), compared with the Oracle and Python numbers typed in a text box
- A small table copied from `outputs/reconciliation_result.csv` showing PASS for every month

## 5. Before you save

- Give every visual a clear title and axis labels; use one consistent colour for "cancelled".
- Test every slicer and the drill-down.
- Take screenshots of all four pages into `screenshots/` (names: `pbi_page1_overview.png` ...).
- Compare the Total Bookings and Cancellation Rate cards with SQL Q1 - they must match exactly.
