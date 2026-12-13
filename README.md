# Hotel Booking and Cancellation Analysis

End-to-end data analytics project using **Python**, **Oracle SQL** and **Power BI** to analyse why hotel bookings are cancelled and which bookings are most at risk.

**Author:** Aayushi Sharma - B.Tech CSE, ABES Engineering College, Ghaziabad


---

## Problem

Cancellations leave hotel rooms empty and cost revenue. Using the Hotel Booking Demand dataset, this project analyses booking behaviour, cancellation trends, revenue risk, customer segments, and booking profiles to identify the major drivers behind hotel booking cancellations.

---

## Architecture

```text
hotel_bookings.csv -> Python (clean + analyze) -> Clean Dataset
                                       |
                                       v
                                Oracle SQL
                                       |
                                       v
                                  Power BI
```

Star Schema Diagram: `docs/schema.md`

---

## Tech Stack

- Python 3.13
- Pandas
- Matplotlib
- Oracle SQL
- Power BI Desktop
- Git & GitHub
- Streamlit

---

## Repository Structure

```text
app/
 └── streamlit_app.py

data/
 ├── raw/
 └── processed/

docs/
 ├── data_dictionary.md
 ├── data_quality_report.md
 ├── demo_video_script.md
 ├── final_submission_checklist.md
 ├── github_setup.md
 ├── insights_key_numbers.md
 ├── insights_summary.md
 ├── problem_statement_and_kpis.md
 ├── project_explanation_and_summary.md
 ├── project_synopsis.md
 ├── schema.md
 └── SRS.md

notebooks/
 └── Hotel_Booking_Cancellation_Analysis.ipynb

outputs/
 ├── data_quality_log.csv
 ├── multiple analysis csv files

powerbi/
 ├── Hotel_Booking_Cancellation_Analysis.pbix
 └── powerbi_build_guide.md

python/
 ├── 01_clean_data.py
 ├── 02_analysis.py
 ├── 03_reconcile.py
 └── oracle_connection.py

screenshots/
 ├── er_diagram.png
 ├── python charts
 ├── powerbi screenshots
 └── test_results.png

sql/
 ├── 01_ddl.sql
 ├── 02_load_staging.md
 ├── 03_transform.sql
 ├── 04_kpi_queries.sql
 ├── 05_views.sql
 ├── 06_reconciliation.sql
 └── stg_load.ctl

tests/
 └── test_pipeline.py

README.md
requirements.txt
STEP_BY_STEP_GUIDE.md
```

---

## How to Run

1. Download the Hotel Booking Demand dataset from Kaggle.

2. Place the dataset in:

```text
data/raw/hotel_bookings.csv
```

3. Install required packages:

```bash
python -m pip install -r requirements.txt
```

4. Run data cleaning:

```bash
python python/01_clean_data.py
```

5. Run analysis:

```bash
python python/02_analysis.py
```

6. Open Power BI Dashboard:

```text
Hotel_Booking_Cancellation_Analysis.pbix
```
7. Run Streamlit Dashboard

python -m streamlit run app/streamlit_app.py

---

## Data Quality

The following cleaning steps were performed:

- Missing country values filled with "Unknown"
- Missing children values replaced with 0
- Agent and company columns removed
- Duplicate records removed
- Invalid zero-guest bookings removed
- Negative ADR records removed
- Outliers identified and flagged
- Zero-night bookings flagged

For detailed cleaning logs refer to:

```text
docs/data_quality_report.md
```

---

## Results

| KPI | Value |
|------|------|
| Total Bookings (Clean) | 87,203 |
| Overall Cancellation Rate | 27.53% |
| Highest-Risk Lead Time Bucket | 365+ Days (40.78%) |
| Highest-Risk Market Segment | Undefined (100%) |
| Highest-Risk Booking Profile | 181–365 Days / Non Refund / Groups |
| Revenue At Risk | 11,408,703 |

---

## Key Insights

### Seasonality

- Highest cancellation month: August 2017 (36.72%)
- Lowest cancellation month: November 2015 (14.59%)

### Lead Time

Customers booking more than 365 days in advance showed the highest cancellation rates.

### Deposit Type

Non Refund bookings recorded the highest cancellation rate at 94.70%.

### Revenue Impact

Cancelled bookings represented approximately 11.4 million in revenue risk.

### High-Risk Booking Profile

- Lead Time: 181–365 Days
- Deposit Type: Non Refund
- Market Segment: Groups

Cancellation Rate:

```text
98.43%
```

Bookings:

```text
255
```

---

## Validation

- Python cleaning completed successfully.
- Analysis outputs generated successfully.
- Power BI dashboard matches generated KPI values.
- Data quality reports generated successfully.

---

## Dashboard Preview

### Streamlit Dashboard

streamlit_dashboard.png

### Testing Results

test_results.png

### ER Diagram

er_diagram.png

### Executive Overview

Screenshot 2026-12-12 234755.png

### Cancellation Analysis

Screenshot 2026-12-12 234842.png

### Revenue Analysis

Screenshot 2026-12-12 234924.png

### Customer Behaviour

Screenshot 2026-12-12 235026.png

### Python Charts

python_monthly_cancellation.png

python_leadtime_cancellation.png

---

## Files Generated

### Reports

- docs/data_quality_report.md
- docs/insights_summary.md
- docs/project_explanation_and_summary.md

### Outputs

- outputs/data_quality_log.csv
- outputs/insights_key_numbers.md

### Dashboard

- Hotel_Booking_Cancellation_Analysis.pbix

---

## Limitations

- Dataset contains only two Portuguese hotels.
- Time period covers July 2015 to August 2017.
- Analysis identifies correlation rather than causation.
- Cancellation date is not available and only arrival date analysis was performed.

---

## Future Improvements

- Machine Learning cancellation prediction model
- Revenue forecasting
- Real-time dashboard integration
- Customer segmentation and retention analysis

---

## Data Source

Antonio, N., de Almeida, A., Nunes, L. (2019)

Hotel Booking Demand Datasets

Data in Brief, Volume 22, Pages 41-49

Kaggle Dataset:
Hotel Booking Demand

---

## Project Status

✅ Dataset Downloaded

✅ Data Cleaning

✅ Data Analysis

✅ KPI Generation

✅ Power BI Dashboard

✅ Insights Summary

✅ Documentation

✅ Streamlit Dashboard

✅ Jupyter Notebook

✅ Testing Script

✅ SRS Documentation

✅ Project Synopsis

✅ Data Dictionary

✅ GitHub Ready


