# GitHub Setup

## Repository name
`hotel-booking-cancellation-analysis`

## Description (paste into the "About" box)
Hotel booking cancellation analysis: Python (pandas) cleaning, Oracle SQL star schema with window functions, and a Power BI dashboard, with reconciled KPIs across all three tools.

## Topics
`data-analysis` `python` `pandas` `oracle-sql` `power-bi` `star-schema` `dashboard` `hotel-bookings` `data-cleaning` `sql`

## Commands (run in the project folder)
```bash
git init
git add .
git commit -m "Initial project structure, README and documentation"
git branch -M main
git remote add origin https://github.com/<your-username>/hotel-booking-cancellation-analysis.git
git push -u origin main
```

## Suggested commit history (shows real progress - commit as you finish each step)
1. `Add project structure, problem statement and KPI definitions`
2. `Add Python cleaning script and data quality report`
3. `Add Oracle DDL, load and transform scripts`
4. `Add KPI queries, views and reconciliation tests`
5. `Add Python analysis and reconciliation scripts`
6. `Add Power BI dashboard and screenshots`
7. `Add insights summary, demo video link and final README`

## Before you push
- `data/raw/hotel_bookings.csv` stays out of Git (already in `.gitignore`).
- Commit the `.pbix` file (it should be small; if it exceeds 100 MB use Git LFS).
- Add screenshots to `screenshots/` and link them in the README.
- Tick "Add a README" only if you create the repo empty - this one already has one.
