# Hotel Booking and Cancellation Analysis

End-to-end Data Analytics project using **Python**, **Oracle SQL**, **Power BI**, and **Streamlit** to analyze hotel booking cancellations, identify high-risk booking profiles, and estimate revenue impact.

**Author:** Aayushi Sharma  
**Program:** B.Tech (CSE), ABES Engineering College, Ghaziabad

---

# Problem

Hotel booking cancellations reduce occupancy rates and lead to significant revenue loss. Using the Hotel Booking Demand dataset, this project analyzes booking patterns, customer behavior, lead times, market segments, and deposit types to identify the major drivers of cancellations and revenue risk.

---

# Objectives

1. Calculate hotel booking cancellation rates.
2. Identify factors influencing booking cancellations.
3. Estimate revenue at risk due to canceled bookings.
4. Build interactive dashboards for business decision-making.

---

# Architecture

```text
Hotel Booking Demand Dataset
                |
                v
      Python Data Cleaning
                |
                v
        Cleaned Dataset
           /       \
          /         \
         v           v
   Oracle SQL    Streamlit
         |
         v
      Power BI
```

Star Schema Documentation:

```text
docs/schema.md
```

ER Diagram:

```text
screenshots/er_diagram.png
```

---

# Tech Stack

- Python 3.13
- Pandas
- Matplotlib
- Streamlit
- Oracle SQL
- Power BI Desktop
- Git & GitHub

---

# Repository Structure

```text
app/
 └── streamlit_app.py

data/
 ├── raw/
 └── processed/

docs/
 ├── SRS.md
 ├── project_synopsis.md
 ├── problem_statement_and_kpis.md
 ├── data_dictionary.md
 ├── Data_Dictionary.xlsx
 ├── data_quality_report.md
 ├── schema.md
 ├── insights_summary.md
 ├── project_explanation_and_summary.md
 ├── 03_Final_Project_Report.md
 ├── demo_video_script.md
 └── final_submission_checklist.md

notebooks/
 └── Hotel_Booking_Cancellation_Analysis.ipynb

outputs/
 ├── data_quality_log.csv
 ├── insights_key_numbers.md
 ├── test_results.csv
 └── analysis csv outputs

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
 ├── streamlit_dashboard.png
 ├── test_results.png
 ├── powerbi screenshots
 └── python charts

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

# How to Run

## 1. Download Dataset

Download the Hotel Booking Demand Dataset and place it in:

```text
data/raw/hotel_bookings.csv
```

## 2. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## 3. Run Data Cleaning

```bash
python python/01_clean_data.py
```

## 4. Run Analysis

```bash
python python/02_analysis.py
```

## 5. Run Automated Tests

```bash
python tests/test_pipeline.py
```

## 6. Open Power BI Dashboard

```text
powerbi/Hotel_Booking_Cancellation_Analysis.pbix
```

## 7. Run Streamlit Dashboard

```bash
python -m streamlit run app/streamlit_app.py
```

---

# Data Quality

The following data-quality issues were handled:

- Missing country values filled with "Unknown"
- Missing children values replaced with 0
- Agent column removed
- Company column removed
- Duplicate records removed
- Invalid zero-guest bookings removed
- Negative ADR records removed
- ADR outliers flagged
- Zero-night bookings flagged

Detailed report:

```text
docs/data_quality_report.md
```

---

# Results

| KPI | Value |
|------|------|
| Total Bookings (Clean) | 87,203 |
| Overall Cancellation Rate | 27.53% |
| Highest-Risk Lead Time Bucket | 365+ Days (40.78%) |
| Highest-Risk Market Segment | Undefined (100%) |
| Highest-Risk Booking Profile | 181–365 Days / Non Refund / Groups |
| Revenue At Risk | 11,408,703 |

---

# Key Insights

## Seasonality

- Highest cancellation month: August 2017 (36.72%)
- Lowest cancellation month: November 2015 (14.59%)

## Lead Time

Customers booking more than 365 days in advance exhibited the highest cancellation rates.

## Deposit Type

Non Refund bookings recorded the highest cancellation rate at 94.70%.

## Revenue Impact

Approximately 11.4 million in revenue was at risk because of canceled bookings.

## High-Risk Booking Profile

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

# Validation

- Python cleaning completed successfully.
- Analysis outputs generated successfully.
- Streamlit dashboard executed successfully.
- Automated tests executed successfully.
- Data quality reports generated successfully.

---

# Dashboard Preview

### Streamlit Dashboard

```text
screenshots/streamlit_dashboard.png
```

### Testing Results

```text
screenshots/test_results.png
```

### ER Diagram

```text
screenshots/er_diagram.png
```

### Executive Overview

```text
screenshots/Screenshot 2026-12-12 234755.png
```

### Cancellation Analysis

```text
screenshots/Screenshot 2026-12-12 234842.png
```

### Revenue Analysis

```text
screenshots/Screenshot 2026-12-12 234924.png
```

### Customer Behaviour

```text
screenshots/Screenshot 2026-12-12 235026.png
```

---

# Files Generated

## Reports

- docs/data_quality_report.md
- docs/insights_summary.md
- docs/project_explanation_and_summary.md
- docs/03_Final_Project_Report.md

## Outputs

- outputs/data_quality_log.csv
- outputs/insights_key_numbers.md
- outputs/test_results.csv

## Dashboards

- powerbi/Hotel_Booking_Cancellation_Analysis.pbix
- app/streamlit_app.py

## Notebook

- notebooks/Hotel_Booking_Cancellation_Analysis.ipynb

---

# Limitations

- Dataset contains only two Portuguese hotels.
- Time period covers July 2015 to August 2017.
- Analysis identifies correlation rather than causation.
- Cancellation date is not available.

---

# Future Improvements

- Machine Learning cancellation prediction model
- Revenue forecasting
- Real-time dashboard integration
- Customer segmentation and retention analysis

---

# Data Source

Antonio, N., de Almeida, A., Nunes, L. (2019)

Hotel Booking Demand Datasets

Data in Brief, Volume 22, Pages 41–49

Kaggle Dataset: Hotel Booking Demand

---

# AI Usage

Microsoft Copilot was used for project documentation support, report structuring, dashboard planning, and code explanation assistance.

All analysis, validation, dashboard development, testing, and interpretation were performed by the project author.

---

# Project Status

✅ Dataset Downloaded

✅ Data Cleaning

✅ Data Analysis

✅ KPI Generation

✅ Oracle SQL Scripts

✅ Power BI Dashboard

✅ Streamlit Dashboard

✅ Jupyter Notebook

✅ Testing Script

✅ Data Dictionary

✅ SRS Documentation

✅ Project Synopsis

✅ Final Project Report

✅ Insights Summary

✅ Documentation

✅ GitHub Ready