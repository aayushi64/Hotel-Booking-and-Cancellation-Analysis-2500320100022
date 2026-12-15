# Voiceover script (3:00) - Hotel Booking & Cancellation Analysis

Timings match the video. Read each block while its slide is on screen.

**0:00 - 0:08 | Title**
In this project I analyse hotel booking cancellations: why they happen, which bookings are riskiest, and how much revenue is exposed.

**0:08 - 0:22 | The problem**
Cancellations leave rooms empty and make planning harder. I set out to answer five questions, from how many bookings are cancelled to how much revenue is exposed.

**0:22 - 0:34 | Approach**
I started from the public Hotel Booking Demand dataset, cleaned it in Python, then fed the same clean data into a SQL star schema, Power BI and a Streamlit app.

**0:34 - 0:48 | Cleaning**
Cleaning mattered. I removed about thirty-two thousand duplicate rows, dropped invalid bookings, filled missing countries, and flagged outliers instead of deleting them.

**0:48 - 1:02 | KPIs**
Across those bookings, 27.5 percent were cancelled. Cancelled stays carry an estimated 11.4 million in revenue at risk, which is an exposure estimate, not confirmed loss.

**1:02 - 1:16 | Deposit type**
Deposit type is the headline driver. Non-refundable bookings were cancelled 94.7 percent of the time, versus about 27 percent with no deposit, which is worth a policy review.

**1:16 - 1:30 | Lead time**
Lead time matters too. Cancellation climbs steadily from about 8 percent for last-minute bookings to about 40 percent for bookings made six months or more ahead.

**1:30 - 1:44 | Market segment**
By market segment, Online travel agents cancel most at about 35 percent, while corporate, direct and offline agent bookings stay between 12 and 15 percent.

**1:44 - 1:56 | Seasonality**
Cancellation rates vary by month, peaking in August 2017 at 36.7 percent, against a low of 14.6 percent in November 2015.

**1:56 - 2:10 | Risk profiles**
Long-lead, non-refundable group bookings were cancelled 98.4 percent of the time across 255 bookings. That is an association in the data, not proof of cause.

**2:10 - 2:24 | Streamlit**
All of this is explorable in a live Streamlit dashboard, with filters for hotel, segment, deposit and lead time, plus a risk matrix and a historical risk estimator.

**2:24 - 2:34 | SQL and Power BI**
The same data is modelled as a star schema in SQL, with one fact table and four dimensions, and presented in a four-page Power BI report.

**2:34 - 2:44 | Testing**
I validated the pipeline with ten automated tests: nine pass, covering duplicates, IDs, dates and revenue maths, and one Oracle reconciliation check is still pending.

**2:44 - 2:54 | Limits and next steps**
Limits: two Portuguese hotels, 2015 to 2017, and the findings are associations, not causes. Next steps: a cancellation prediction model, revenue forecasting and customer segmentation.

**2:54 - 3:00 | Close**
Thanks for watching. The full code, report and live dashboard are linked above.
