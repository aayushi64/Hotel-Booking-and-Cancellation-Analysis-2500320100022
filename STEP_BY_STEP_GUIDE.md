# Step-by-Step Guide: Hotel Booking and Cancellation Analysis

Estimated time: about 8-12 hours spread over 4-5 days.

## Day 1 - Setup and cleaning
1. Install: Python 3.10+, Oracle Database XE + SQL Developer, Power BI Desktop (Windows), Git, VS Code.
2. Create a free Kaggle account and download **Hotel booking demand** (`hotel_bookings.csv`) into `data/raw/`.
3. Run `pip install -r requirements.txt`.
4. Run `python python/01_clean_data.py`. Read `docs/data_quality_report.md` and add 2-3 sentences of your own.
5. Run `python python/02_analysis.py`. Open `docs/insights_key_numbers.md` and `screenshots/`.
6. First Git commit (see `docs/github_setup.md`).

## Day 2 - Oracle
1. In SQL Developer create a user/schema (e.g. `hotel_user`) and connect.
2. Run `sql/01_ddl.sql`.
3. Load the clean CSV into `STG_HOTEL_BOOKINGS` (`sql/02_load_staging.md`).
4. Run `sql/03_transform.sql` - the two printed counts must be equal.
5. Run every query in `sql/04_kpi_queries.sql` and read the results.
6. Run `sql/05_views.sql`, then `sql/06_reconciliation.sql` and compare with the expected results in the comments.

## Day 3 - Reconcile and hand-check
1. Run Q3, export to `outputs/sql_monthly_cancellation.csv` (headers YEAR_MONTH, TOTAL_BOOKINGS, CANCELLED_BOOKINGS).
2. Run `python python/03_reconcile.py` - every month must be PASS.
3. Hand-check one month: run Q12 and count the same month in Excel/Python.
4. Draw/export the ER diagram (`docs/schema.md` -> mermaid.live -> `screenshots/er_diagram.png`).

## Day 4 - Power BI
1. Follow `powerbi/powerbi_build_guide.md`: connect, model, DAX, four pages.
2. Check the dashboard totals against SQL Q1.
3. Screenshot every page into `screenshots/`. Save the `.pbix` into `powerbi/`.

## Day 5 - Write-up, video, GitHub
1. Write `docs/insights_summary.md` using real numbers.
2. Fill the Results table in `README.md`; remove guidance text.
3. Read `docs/project_explanation_and_summary.md` and practise the viva questions.
4. Record the demo (`docs/demo_video_script.md`) and upload as Unlisted.
5. Push to GitHub, set description and topics (`docs/github_setup.md`).
6. Tick every box in `docs/final_submission_checklist.md`.

## If something goes wrong
- **Python can't find the CSV:** the file must be exactly `data/raw/hotel_bookings.csv`.
- **Import wizard fails on a column:** make sure you imported the *clean* CSV, not the raw one.
- **Row counts differ between staging and fact:** run test T2 in `sql/06_reconciliation.sql` to find the lost rows.
- **Power BI cannot connect to Oracle:** install the 64-bit Oracle client, or use the CSV-export option in the guide.
