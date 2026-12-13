# Software Requirements Specification (SRS)

## 1. Introduction

### Purpose

The purpose of this project is to analyze hotel booking cancellation patterns using historical booking data and provide insights that help reduce cancellation-related revenue loss.

### Scope

The system cleans hotel booking data, calculates KPIs, performs cancellation analysis, generates reports, and visualizes findings through Power BI dashboards.

---

## 2. Overall Description

### Users

- Hotel Managers
- Business Analysts
- Data Analysts
- Students and Researchers

### Assumptions

- Input data is available in CSV format.
- Required software is installed.
- Users have basic knowledge of Power BI and Python.

### Constraints

- Analysis depends on historical booking data.
- Results are limited to available dataset attributes.
- No real-time booking integration.

---

## 3. Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR1 | Load hotel booking dataset | High |
| FR2 | Clean and validate booking data | High |
| FR3 | Generate data quality report | High |
| FR4 | Calculate cancellation KPIs | High |
| FR5 | Generate analytical charts | High |
| FR6 | Support SQL-based reporting | Medium |
| FR7 | Produce Power BI dashboard | High |
| FR8 | Generate insights summary | High |
| FR9 | Export reports and outputs | Medium |
| FR10 | Identify high-risk booking profiles | High |

---

## 4. Non-Functional Requirements

| ID | Requirement | Measurement |
|----|-------------|-------------|
| NFR1 | Accuracy | KPI values must match generated outputs |
| NFR2 | Reliability | Scripts complete successfully without failures |
| NFR3 | Performance | Cleaning process completes within reasonable time |
| NFR4 | Usability | Dashboard pages are clearly labeled |
| NFR5 | Maintainability | Code organized into separate modules |
| NFR6 | Reproducibility | Results reproducible using same dataset |

---

## 5. Data Requirements

### Input Data

- Hotel Booking Demand Dataset
- CSV format

### Output Data

- Cleaned dataset
- KPI reports
- Charts
- Dashboard visuals
- Insights summary

### Key Fields

- Hotel
- Lead Time
- Market Segment
- Deposit Type
- ADR
- Arrival Date
- Cancellation Status

---

## 6. Acceptance Criteria

- Dataset successfully cleaned
- Data quality report generated
- KPIs generated successfully
- Charts created successfully
- Power BI dashboard completed
- Insights summary completed
- Documentation completed
- Results validated against generated outputs