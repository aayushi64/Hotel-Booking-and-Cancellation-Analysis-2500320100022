# Hotel Booking and Cancellation Analysis

An end-to-end Data Analytics and Business Intelligence project using **Python**, **Oracle SQL**, **Power BI**, and **Streamlit** to analyze hotel booking cancellations, identify high-risk booking patterns, and quantify potential revenue exposure.

- **Author:** Aayushi Sharma
- **Program:** B.Tech in Computer Science and Engineering
- **Institution:** ABES Engineering College, Ghaziabad, Uttar Pradesh

---

## 1. Project Overview

Hotel booking cancellations create significant operational challenges for hospitality businesses by reducing occupancy rates, disrupting resource planning, and increasing potential revenue exposure.

This project uses the **Hotel Booking Demand dataset** to investigate booking patterns, customer behavior, lead times, market segments, deposit policies, and cancellation trends.

Through data cleaning, exploratory data analysis, SQL-based data management, and interactive dashboards, the project transforms raw booking data into meaningful business insights that can support better reservation management and decision-making.

---

## 2. Problem Statement

Hotel businesses need to understand the factors associated with booking cancellations to improve reservation management and minimize potential revenue loss.

This project addresses the following business questions:

- What proportion of hotel bookings are canceled?
- Which booking characteristics are associated with higher cancellation rates?
- How do lead time, deposit type, and market segment influence cancellation patterns?
- Which customer and booking segments represent the highest cancellation exposure?
- What is the estimated revenue associated with canceled bookings?

---

## 3. Project Objectives

1. Calculate and analyze overall hotel booking cancellation rates.
2. Identify booking characteristics and customer segments associated with cancellations.
3. Evaluate seasonal and monthly cancellation patterns.
4. Estimate potential revenue exposure from canceled bookings.
5. Develop interactive dashboards for data exploration and business decision-making.
6. Validate data quality and maintain consistency across analytical outputs.

---

## 4. Technology Stack

| Technology | Purpose |
| :--- | :--- |
| **Python 3.13** | Data cleaning, transformation, and analysis |
| **Pandas** | Data manipulation and analysis |
| **Matplotlib & Plotly** | Data visualization |
| **Oracle SQL** | Database design, transformations, and KPI queries |
| **Power BI Desktop** | Interactive business intelligence dashboard |
| **Streamlit** | Interactive Python-based analytics application |
| **Jupyter Notebook** | Exploratory data analysis |
| **Git & GitHub** | Version control and project management |

---

## 5. Project Architecture

The project follows a multi-stage analytical workflow, beginning with raw data preparation and progressing toward business intelligence and interactive reporting.

```text
             Hotel Booking Demand Dataset
                         |
                         v
               Python Data Cleaning
                         |
                         v
                  Cleaned Dataset
                         |
              +----------+----------+
              |                     |
              v                     v
          Oracle SQL            Streamlit
              |
              v
           Power BI
              |
              v
       Business Insights
```

**Note:** This diagram represents the project's analytical workflow and does not imply that all dashboard components are directly integrated with Oracle.

### Analytical Workflow

1. Dataset acquisition and inspection.
2. Data cleaning and preprocessing using Python.
3. Exploratory data analysis and KPI generation.
4. SQL schema design and analytical query preparation.
5. Interactive dashboard development.
6. Automated testing and output validation.
7. Documentation and project reporting.

---

## 6. Repository Structure

```text
hotel-booking-cancellation-analysis/
│
├── app/
│   └── streamlit_app.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
│   ├── SRS.md
│   ├── project_synopsis.md
│   ├── problem_statement_and_kpis.md
│   ├── data_dictionary.md
│   ├── Data_Dictionary.xlsx
│   ├── data_quality_report.md
│   ├── schema.md
│   ├── insights_summary.md
│   ├── project_explanation_and_summary.md
│   ├── 03_Final_Project_Report.md
│   ├── demo_video_script.md
│   └── final_submission_checklist.md
│
├── notebooks/
│   └── Hotel_Booking_Cancellation_Analysis.ipynb
│
├── outputs/
│   ├── data_quality_log.csv
│   ├── insights_key_numbers.md
│   ├── test_results.csv
│   └── analysis_outputs/
│
├── powerbi/
│   ├── Hotel_Booking_Cancellation_Analysis.pbix
│   └── powerbi_build_guide.md
│
├── python/
│   ├── 01_clean_data.py
│   ├── 02_analysis.py
│   ├── 03_reconcile.py
│   └── oracle_connection.py
│
├── screenshots/
│   ├── er_diagram.png
│   ├── streamlit_dashboard.png
│   ├── test_results.png
│   ├── python_monthly_cancellation.png
│   ├── python_leadtime_cancellation.png
│   └── additional_dashboard_captures/
│
├── sql/
│   ├── 01_ddl.sql
│   ├── 02_load_staging.md
│   ├── 03_transform.sql
│   ├── 04_kpi_queries.sql
│   ├── 05_views.sql
│   ├── 06_reconciliation.sql
│   └── stg_load.ctl
│
├── tests/
│   └── test_pipeline.py
│
├── README.md
├── requirements.txt
└── STEP_BY_STEP_GUIDE.md
```

---

## 7. Data Preparation and Quality Management

The raw dataset was processed using Python to improve data consistency and analytical reliability.

The following data-quality operations were implemented:

- Missing country values replaced with `Unknown`.
- Missing children values handled by replacing them with `0`.
- `Agent` and `Company` columns removed from the analytical dataset.
- Duplicate records removed.
- Invalid bookings with zero guests excluded.
- Records containing negative ADR values removed.
- ADR outliers flagged for analytical review.
- Zero-night bookings flagged separately.

A detailed record of these operations is available in:

`docs/data_quality_report.md`

---

## 8. Key Performance Indicators (KPIs)

The following KPIs were generated from the cleaned dataset:

| KPI | Result |
| :--- | ---: |
| Total Clean Bookings | 87,203 |
| Overall Cancellation Rate | 27.53% |
| Highest-Risk Lead Time Bucket | 365+ Days |
| Cancellation Rate (365+ Days) | 40.78% |
| Online TA Cancellation Rate | ~35.39% |
| Estimated Revenue at Risk | 11,408,703.25 |

### Revenue at Risk Calculation

The estimated revenue exposure was calculated using:

$$
\text{Revenue at Risk} = \text{ADR} \times \text{Total Nights}
$$

The calculation considers canceled bookings in the cleaned dataset, excluding zero-night stays and flagged ADR outliers.

This represents estimated revenue exposure rather than confirmed financial loss.

---

## 9. Key Analytical Findings

### 9.1 Seasonal Cancellation Patterns

- August 2017 recorded the highest monthly cancellation rate at **36.72%**.
- November 2015 recorded the lowest monthly cancellation rate at **14.59%**.
- Cancellation behavior varied across the observed booking period.

### 9.2 Lead Time Analysis

- Bookings made more than 365 days in advance exhibited the highest cancellation rate at **40.78%**.
- Longer lead times represent an important factor for identifying booking profiles with higher cancellation exposure.

### 9.3 Market Segment Analysis

- Online Travel Agents (Online TA) recorded an approximate cancellation rate of **35.39%**.
- Groups also represent an important high-volume segment for cancellation monitoring.
- Very small categories, such as Undefined, were excluded from primary business conclusions because of insufficient booking volume.

### 9.4 Deposit Type Analysis

Non Refund bookings demonstrated high cancellation exposure within the identified risk profiles. This warrants further investigation into booking policies and deposit-related customer behavior.

### 9.5 Highest-Risk Booking Profile

The analysis identified the following combination as a particularly high-risk booking profile:

| Attribute | Value |
| :--- | :--- |
| Lead Time | 181–365 Days |
| Deposit Type | Non Refund |
| Market Segment | Groups |
| Cancellation Rate | 98.43% |
| Number of Bookings | 255 |

This finding represents an observed association within the dataset, not proof of causation.

### 9.6 Revenue Impact

The estimated revenue associated with canceled bookings was:

**11,408,703.25**

This metric represents estimated revenue exposure based on ADR and total nights, rather than confirmed financial loss.

---

## 10. Dashboards and Visualizations

The project includes multiple analytical interfaces and visual outputs.

### Power BI Dashboard

- Interactive business intelligence reporting.
- KPI monitoring and cancellation analysis.
- Visual exploration of booking patterns.

### Streamlit Dashboard

- Interactive data exploration.
- Cancellation and booking analysis.
- Business-oriented KPI presentation.

### Python Visualizations

- Monthly cancellation trends.
- Lead-time-based cancellation analysis.
- Supporting analytical charts.

### Supporting Screenshots

Dashboard captures, testing evidence, and analytical visualizations are maintained in the `screenshots/` directory.

---

## 11. Database Design and Oracle SQL

The project includes Oracle SQL scripts for database preparation and analytical processing.

The SQL implementation covers:

- Table and schema creation.
- Staging data preparation.
- Data transformation.
- KPI calculation queries.
- Analytical views.
- Python-to-SQL reconciliation design.

**Implementation Status:** SQL scripts have been authored and prepared. Live execution and reconciliation against a local Oracle Database are pending.

**Schema Documentation:** `docs/schema.md`

---

## 12. Testing and Validation

An automated test suite was developed to validate the analytical pipeline.

**Test File:** `tests/test_pipeline.py`

**Test Results:** `outputs/test_results.csv`

The validation process includes:

- Python data-cleaning execution.
- Analytical output generation.
- Data-quality report generation.
- Streamlit application execution.
- Automated test execution (T01–T10).
- Generation of supporting output files.

The current validation results are documented in the `outputs/` directory.

---

## 13. How to Run the Project

### Prerequisites

- Python 3.13
- Git
- Power BI Desktop (for the Power BI dashboard)
- Oracle Database (for live SQL execution)

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/hotel-booking-cancellation-analysis.git

cd hotel-booking-cancellation-analysis
```

### Step 2: Download the Dataset

Download the Hotel Booking Demand dataset and place the original CSV file at:

```text
data/raw/hotel_bookings.csv
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Run Data Cleaning

```bash
python python/01_clean_data.py
```

### Step 5: Perform Data Analysis

```bash
python python/02_analysis.py
```

### Step 6: Execute Automated Tests

```bash
python tests/test_pipeline.py
```

### Step 7: Launch the Streamlit Dashboard

```bash
python -m streamlit run app/streamlit_app.py
```

### Step 8: Open the Power BI Dashboard

Open the following file using Power BI Desktop:

```text
powerbi/Hotel_Booking_Cancellation_Analysis.pbix
```

**Note:** Oracle SQL execution requires a configured local Oracle Database and appropriate connection settings.

---

## 14. Project Limitations

- The dataset covers only two hotels located in Portugal.
- The observation period extends from July 2015 to August 2017.
- The analysis identifies statistical associations and does not establish causal relationships.
- Cancellation dates are not available in the original dataset.
- Estimated revenue exposure should not be interpreted as actual realized financial loss.
- Live Oracle database execution and reconciliation have not yet been completed.

---

## 15. Future Enhancements

Potential extensions to the project include:

1. **Machine Learning:** Develop a predictive model to estimate the probability of booking cancellation.
2. **Revenue Forecasting:** Estimate future revenue exposure using historical booking patterns.
3. **Advanced Customer Segmentation:** Identify customer groups based on booking and cancellation behavior.
4. **Retention Strategies:** Explore targeted interventions for high-risk booking profiles.
5. **Real-Time Analytics:** Integrate live booking data for continuous monitoring.
6. **Database Integration:** Complete Oracle execution and automated reconciliation across analytical layers.

---

## 16. References and Dataset

### Research Paper

Antonio, N., de Almeida, A., & Nunes, L. (2019). Hotel Booking Demand Datasets. *Data in Brief, 22*, 41–49.

### Dataset

**Hotel Booking Demand Dataset (Kaggle)**

The dataset contains hotel booking information used for analyzing customer behavior, reservation patterns, and cancellation trends.

---

## 17. AI Assistance Disclosure

Microsoft Copilot was used to support project documentation, report structuring, dashboard planning, and code explanation.

The project implementation, analytical validation, dashboard development, testing, and interpretation were carried out by the project author, with AI assistance used as a supporting resource.

---

## 18. Project Completion Status

| Component | Status |
| :--- | :--- |
| Dataset Acquisition | Completed |
| Data Cleaning | Completed |
| Exploratory Data Analysis | Completed |
| KPI Generation | Completed |
| Python Visualizations | Completed |
| Power BI Dashboard | Completed |
| Streamlit Dashboard | Completed |
| Jupyter Notebook | Completed |
| Automated Testing | Completed |
| Data Dictionary | Completed |
| SRS Documentation | Completed |
| Project Synopsis | Completed |
| Final Project Report | Completed |
| Insights Summary | Completed |
| Technical Documentation | Completed |
| Oracle SQL Scripts | Prepared |
| Live Oracle Execution | Pending |
| GitHub Repository | Ready |

---

**Project:** Hotel Booking and Cancellation Analysis  
**Author:** Aayushi Sharma  
**Institution:** ABES Engineering College, Ghaziabad  
**Domain:** Data Analytics | Business Intelligence | Data Visualization