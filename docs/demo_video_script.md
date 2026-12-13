# Demo Video Script (target 5-6 minutes)

Record with Xbox Game Bar (Win+G) or OBS, 1080p, microphone on. Use your own words - the lines below are a guide.
Upload to YouTube as **Unlisted** (or Google Drive with link sharing) and paste the link in the README.

| Time | Show on screen | Say (guide) |
|---|---|---|
| 0:00-0:30 | Title slide or README top | "Hi, I'm Aayushi Sharma from ABES Engineering College. This is my Hotel Booking Cancellation Analysis project using Python, Oracle SQL and Power BI." |
| 0:30-1:00 | `docs/problem_statement_and_kpis.md` | State the problem and the 4 questions the project answers. |
| 1:00-2:00 | Python: run `01_clean_data.py`, show `data_quality_report.md` | "The script found X duplicates, Y zero-guest rows ... Here is how each issue was handled." |
| 2:00-3:15 | SQL Developer: ER diagram, run `03_transform.sql` counts, Q3 and Q10 | "Data goes from staging into a star schema. This window-function query shows month-over-month change. This one finds the high-risk profile." |
| 3:15-3:55 | Reconciliation: run `03_reconcile.py` | "Python and Oracle agree on every month - all PASS. Power BI totals match SQL Q1." |
| 3:55-5:15 | Power BI: pages 1-4, use slicers and drill down | Walk through KPIs, trend, lead-time chart, high-risk matrix. Click a slicer, drill from year to month. |
| 5:15-5:45 | `docs/insights_summary.md` | Read the 3 headline insights and 1-2 recommendations. |
| 5:45-6:00 | GitHub repo page | "Everything, including the README and scripts, is on GitHub. Thank you." |

Checklist before recording: close notifications, zoom in on code, run all scripts once so output is ready,
keep the dashboard on the final filtered-clear state.
