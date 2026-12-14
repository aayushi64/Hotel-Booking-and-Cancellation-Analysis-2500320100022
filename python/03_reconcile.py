"""
03_reconcile.py
Compares the Python monthly cancellation table with the Oracle export.

Steps:
1. Run query Q3 from sql/04_kpi_queries.sql in SQL Developer.
2. Export the result as CSV -> outputs/oracle_monthly_cancellation.csv
   (columns: YEAR_MONTH, TOTAL_BOOKINGS, CANCELLED_BOOKINGS)
3. Run: python python/03_reconcile.py
Writes outputs/reconciliation_result.csv.
"""

from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
ORACLE_CSV = ROOT / "outputs" / "oracle_monthly_cancellation.csv"
PYTHON_CSV = ROOT / "outputs" / "python_monthly_cancellation.csv"
OUT_CSV = ROOT / "outputs" / "reconciliation_result.csv"

if not ORACLE_CSV.exists():
    raise FileNotFoundError(
        f"Oracle export not found at {ORACLE_CSV}. "
        "Run live Oracle query first and export to outputs/oracle_monthly_cancellation.csv."
    )

py = pd.read_csv(PYTHON_CSV)
sql = pd.read_csv(ORACLE_CSV)
sql.columns = [c.strip().lower() for c in sql.columns]
sql = sql.rename(columns={"year_month": "arrival_year_month"})

m = py.merge(
    sql,
    on="arrival_year_month",
    how="outer",
    suffixes=("_py", "_sql"),
    indicator=True,
)
m["bookings_match"] = m["total_bookings_py"] == m["total_bookings_sql"]
m["cancelled_match"] = m["cancelled_bookings_py"] == m["cancelled_bookings_sql"]
m["status"] = (
    m["bookings_match"] & m["cancelled_match"] & (m["_merge"] == "both")
).map({True: "PASS", False: "FAIL"})

m.to_csv(OUT_CSV, index=False)

print(
    m[
        [
            "arrival_year_month",
            "total_bookings_py",
            "total_bookings_sql",
            "cancelled_bookings_py",
            "cancelled_bookings_sql",
            "status",
        ]
    ].to_string(index=False)
)
print(f"\n{(m['status'] == 'PASS').sum()} of {len(m)} months PASS")