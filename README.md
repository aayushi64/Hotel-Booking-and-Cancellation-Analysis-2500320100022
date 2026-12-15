# Hotel Booking and Cancellation Analysis

An end-to-end Data Analytics and Business Intelligence project using **Python**, **Power BI**, and **Streamlit** to analyze hotel booking cancellations, identify high-risk booking patterns, and quantify potential revenue exposure.

- **Author:** Aayushi Sharma
- **Program:** B.Tech in Computer Science and Engineering
- **Institution:** ABES Engineering College, Ghaziabad, Uttar Pradesh

## Live Links

- **GitHub Repository:** https://github.com/AayushiSharma12/hotel-booking-cancellation-analysis
- **Live Streamlit App:** https://hotel-booking-and-cancellation-analysis-engine.streamlit.app/
- **Video Drive Link:** https://drive.google.com/file/d/1k_SCbNWIWXuw3o5Vg3Xe67ISY9wv7Q8G/view?usp=drivesdk

---

## 1. Project Overview

Hotel booking cancellations create significant operational challenges for hospitality businesses by reducing occupancy rates, disrupting resource planning, and increasing potential revenue exposure.

This project uses the **Hotel Booking Demand dataset** to investigate booking patterns, lead times, market segments, deposit policies, and cancellation trends.

Through data cleaning, exploratory data analysis, and interactive dashboards, the project transforms raw booking data into meaningful business insights that can support better reservation management and decision-making.

---

## 2. Problem Statement

Hotel businesses need to understand the factors associated with booking cancellations to improve reservation management and minimize potential revenue loss.

This project addresses the following business questions:

- What proportion of hotel bookings are canceled?
- Which booking characteristics are associated with higher cancellation rates?
- How do lead time, deposit type, and market segment influence cancellation patterns?
- Which booking segments represent the highest cancellation exposure?
- What is the estimated revenue associated with canceled bookings?

---

## 3. Project Objectives

1. Calculate and analyze overall hotel booking cancellation rates.
2. Identify booking characteristics and segments associated with cancellations.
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
           Power BI             Streamlit
              |                     |
              +----------+----------+
                         |
                         v
                  Business Insights
```

### Analytical Workflow

1. Dataset acquisition and inspection.
2. Data cleaning and preprocessing using Python.
3. Exploratory data analysis and KPI generation.
4. Interactive dashboard development.
5. Automated testing and output validation.
6. Documentation and project reporting.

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
│       ├── hotel_bookings_clean.csv
│       └── removed_rows.csv
│
├── docs/
│   ├── SRS.md
│   ├── project_synopsis.md
│   ├── problem_statement_and_kpis.md
│   ├── data_dictionary.md
│   ├── Data_Dictionary.xlsx
│   ├── data_quality_report.md
│   ├── insights_key_numbers.md
│   ├── insights_summary.md
│   ├── project_explanation_and_summary.md
│   ├── 03_Final_Project_Report.md
│   └── final_submission_checklist.md
│
├── notebooks/
│   └── Hotel_Booking_Cancellation_Analysis.ipynb
│
├── outputs/
│   ├── data_quality_log.csv
│   ├── python_monthly_cancellation.csv
│   ├── python_leadtime_cancellation.csv
│   ├── python_market_segment_cancellation.csv
│   ├── python_channel_cancellation.csv
│   ├── python_country_cancellation.csv
│   ├── python_deposit_cancellation.csv
│   ├── python_high_risk_profiles.csv
│   └── test_results.csv
│
├── powerbi/
│   ├── Hotel_Booking_Cancellation_Analysis.pbix
│   └── powerbi_build_guide.md
│
├── python/
│   ├── 01_clean_data.py
│   └── 02_analysis.py
│
├── screenshots/
│   ├── er_diagram.png
│   ├── test_results.png
│   ├── python_monthly_cancellation.png
│   ├── python_leadtime_cancellation.png
│   ├── python_market_segment_cancellation.png
│   └── python_deposit_type_cancellation.png
│
├── tests/
│   └── test_pipeline.py
│
|
|── video_script
|   └── Voiceover_Script.md
|
├── README.md
└── requirements.txt
```

---

## 7. Data Preparation and Quality Management

The raw dataset was processed using Python to improve data consistency and analytical reliability.

The following data-quality operations were implemented:

- Exact duplicate rows were checked before dropping the Agent and Company columns.
- Dropped records were saved to `data/processed/removed_rows.csv`.
- Individual missing and invalid value counts were logged without double-counting across columns.
- Missing country values were replaced with `Unknown`.
- Missing children values were handled by replacing them with `0`.
- Agent and Company columns were removed from the analytical dataset.
- Invalid bookings with zero guests were excluded.
- Records containing negative ADR values were removed.
- ADR outliers and zero-night bookings were flagged for analytical review.
- The `Undefined` market segment (2 bookings) was excluded from market segment comparisons.

A detailed record of these operations is available in:

`docs/data_quality_report.md`

---

## 8. Key Performance Indicators (KPIs)
The following KPIs were generated from the cleaned dataset:

| KPI | Result |
| :--- | :--- |
| Total Clean Bookings | **87,229** |
| Overall Cancellation Rate | **27.52%** |
| Headline Driver (Non Refund) Rate | **94.70% (n = 1,038)** |
| Estimated Revenue at Risk | **11,408,804.95** |

### Revenue at Risk Calculation

The estimated revenue exposure was calculated using:

\[
\text{Revenue at Risk} = \text{ADR} \times \text{Total Nights}
\]

The calculation considers canceled bookings in the cleaned dataset, excluding zero-night stays and flagged ADR outliers.

**Important:** This represents estimated revenue exposure rather than confirmed financial loss.

---

## 9. Key Analytical Findings

### 9.1 Deposit Type Analysis (Headline Driver)

Deposit type is the headline cancellation driver, with **Non Refund bookings recording a 94.70% cancellation rate (n = 1,038)**.

This warrants close review of non-refundable booking policies and segment-specific cancellation behavior.

### 9.2 Seasonal Cancellation Patterns

- **Highest cancellation rate:** August 2017 — 36.72%.
- **Lowest cancellation rate:** November 2015 — 14.59%.

Cancellation behavior varied across the observed booking period.

### 9.3 Lead Time Analysis

The 365+ days bucket has only 564 bookings and is nearly tied with the 181–365 days bucket in cancellation rate.

Lead time remains a useful indicator when paired with deposit type and booking channel.

### 9.4 Market Segment Analysis

- Online Travel Agents (Online TA) recorded an approximate cancellation rate of **35.39%**.
- Very small categories, such as Undefined (2 bookings), are excluded from market segment comparisons.

### 9.5 Highest-Risk Booking Profile

The analysis identified the following combination as a high-risk booking profile:

| Attribute | Value |
| :--- | :--- |
| Lead Time | 181–365 Days |
| Deposit Type | Non Refund |
| Market Segment | Groups |
| Cancellation Rate | **98.43%** |
| Number of Bookings | **255** |

This finding represents an observed association within the dataset, not proof of causation.

### 9.6 Revenue Impact

The estimated revenue associated with canceled bookings was:

**11,408,703.25**

This metric represents estimated revenue exposure based on ADR and total nights, rather than confirmed financial loss.

---

## 10. Dashboards and Visualizations

### Power BI Dashboard

The `.pbix` report loads the cleaned dataset directly into a single flat table structure without separate DAX measures for Cancellation Rate % or Revenue at Risk.

It supports interactive visual exploration of booking and cancellation patterns.

### Streamlit Dashboard

The Streamlit application provides:

- Interactive data exploration and filtering in Python.
- Cancellation and booking analysis.
- Business-oriented KPI presentation.

### Python Visualizations

The project includes the following analytical visualizations:

- Monthly cancellation trends — `screenshots/python_monthly_cancellation.png`
- Lead-time-based cancellation analysis — `screenshots/python_leadtime_cancellation.png`
- Market-segment cancellation analysis — `screenshots/python_market_segment_cancellation.png`
- Deposit-type cancellation analysis — `screenshots/python_deposit_type_cancellation.png`

---

## 11. Testing and Validation

An automated test suite validates the analytical pipeline.

- **Test File:** `tests/test_pipeline.py`
- **Test Results:** `outputs/test_results.csv`
- **Dataset:** 87,203 clean rows and 29 columns.

### Test Summary

| Test Status | Result |
| :--- | :--- |
| Passed | **9 (T01–T09)** |
| Skipped | **1 (T10)** |
| Total Tests | **10** |

The exact test statuses are recorded in `outputs/test_results.csv`.

---

## 12. How to Run the Project

### Prerequisites

- Python 3.13
- Git
- Power BI Desktop (for the Power BI dashboard)

### Step 1: Clone the Repository

```bash
git clone https://github.com/AayushiSharma12/hotel-booking-cancellation-analysis.git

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

---

## 13. Project Limitations

- The dataset covers only two hotels located in Portugal.
- The observation period extends from July 2015 to August 2017.
- The analysis identifies statistical associations and does not establish causal relationships.
- While `reservation_status_date` is present in the data, this analysis evaluates cancellations by arrival month (`arrival_year_month`).
- Estimated revenue exposure should not be interpreted as actual realized financial loss.

---

## 14. Future Enhancements

Potential extensions to the project include:

- **Machine Learning:** Develop a predictive model to estimate the probability of booking cancellation.
- **Revenue Forecasting:** Estimate future revenue exposure using historical booking patterns.
- **Advanced Customer Segmentation:** Identify customer groups based on booking and cancellation behavior.
- **Retention Strategies:** Explore targeted interventions for high-risk booking profiles.
- **Real-Time Analytics:** Integrate live booking data for continuous monitoring.

---

## 15. References and Dataset

### Research Paper

Antonio, N., de Almeida, A., & Nunes, L. (2019). *Hotel Booking Demand Datasets*. Data in Brief, 22, 41–49.

### Dataset

**Hotel Booking Demand Dataset (Kaggle)**

The dataset contains hotel booking information used for analyzing customer behavior, reservation patterns, and cancellation trends.

---

## 16. AI Assistance Disclosure

AI tools, including Claude, Gemini, and Microsoft Copilot, were used to assist with code review, refactoring, documentation drafting, and verification.

The project implementation, analytical validation, dashboard development, testing, and interpretation were carried out by the project author.

---

## 17. Project Completion Status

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
| Video Submission | Completed |
| GitHub Repository | Ready |

---

**Project:** Hotel Booking and Cancellation Analysis  
**Author:** Aayushi Sharma  
**Institution:** ABES Engineering College, Ghaziabad  
**Domain:** Data Analytics | Business Intelligence | Data Visualization