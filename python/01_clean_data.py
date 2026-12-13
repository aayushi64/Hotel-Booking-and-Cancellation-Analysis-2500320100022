"""
01_clean_data.py
Cleans data/raw/hotel_bookings.csv and writes:
  data/processed/hotel_bookings_clean.csv   -> loaded into Oracle
  outputs/data_quality_log.csv              -> one row per rule: rows affected + action
  docs/data_quality_report.md               -> auto-filled report (edit/extend it)

Run from the project root:  python python/01_clean_data.py
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "hotel_bookings.csv"
CLEAN = ROOT / "data" / "processed" / "hotel_bookings_clean.csv"
LOG = ROOT / "outputs" / "data_quality_log.csv"
REPORT = ROOT / "docs" / "data_quality_report.md"

MONTHS = {m: i for i, m in enumerate(
    ["January", "February", "March", "April", "May", "June", "July",
     "August", "September", "October", "November", "December"], start=1)}

log = []  # (rule_id, issue, rows_affected, action)


def record(rule_id, issue, n, action):
    log.append((rule_id, issue, int(n), action))
    print(f"[{rule_id}] {issue}: {int(n):,} rows -> {action}")


df = pd.read_csv(RAW)  # 'NULL' strings are read as missing values by pandas
n_raw = len(df)
print(f"Raw rows: {n_raw:,}")

# R1 --- tidy text columns
for col in [c for c in df.columns if not pd.api.types.is_numeric_dtype(df[c])]:
    df[col] = df[col].str.strip()

# R2 --- missing values
n = df["country"].isna().sum()
df["country"] = df["country"].fillna("Unknown")
record("R2a", "Missing country", n, "Filled with 'Unknown' (rows kept)")

n = df["children"].isna().sum()
df["children"] = df["children"].fillna(0).astype(int)
record("R2b", "Missing children count", n, "Filled with 0")

# agent / company are mostly missing and are not used in any KPI
n_agent, n_company = df["agent"].isna().sum(), df["company"].isna().sum()
df = df.drop(columns=["agent", "company"])
record("R2c", f"Missing agent ({n_agent:,}) / company ({n_company:,})", n_agent + n_company,
       "Columns dropped - not used by any KPI")

# R3 --- exact duplicate rows
n = df.duplicated().sum()
df = df.drop_duplicates().reset_index(drop=True)
record("R3", "Exact duplicate booking rows", n, "Dropped (first occurrence kept)")

# R4 --- impossible guest count
guests = df["adults"] + df["children"] + df["babies"]
mask = guests == 0
record("R4", "Bookings with zero guests", mask.sum(), "Dropped (invalid booking)")
df = df[~mask].reset_index(drop=True)

# R5 --- negative price
mask = df["adr"] < 0
record("R5", "Negative ADR (average daily rate)", mask.sum(), "Dropped (impossible price)")
df = df[~mask].reset_index(drop=True)

# R6 --- derived columns
df["total_nights"] = df["stays_in_weekend_nights"] + df["stays_in_week_nights"]
df["total_guests"] = df["adults"] + df["children"] + df["babies"]
df["arrival_month_num"] = df["arrival_date_month"].map(MONTHS)
df["arrival_date"] = pd.to_datetime(dict(year=df["arrival_date_year"],
                                         month=df["arrival_month_num"],
                                         day=df["arrival_date_day_of_month"]))
df["arrival_year_month"] = df["arrival_date"].dt.strftime("%Y-%m")
bins = [-1, 7, 30, 90, 180, 365, 10_000]
labels = ["0-7 days", "8-30 days", "31-90 days", "91-180 days", "181-365 days", "365+ days"]
df["lead_time_bucket"] = pd.cut(df["lead_time"], bins=bins, labels=labels).astype(str)

# R7 --- flags (rows are KEPT; KPIs that need them filter on the flag)
df["is_zero_night"] = (df["total_nights"] == 0).astype(int)
record("R7a", "Zero-night stays", df["is_zero_night"].sum(),
       "Kept for cancellation KPIs; excluded from night/revenue KPIs via is_zero_night flag")

q1, q3 = df["adr"].quantile([0.25, 0.75])
fence = q3 + 3 * (q3 - q1)
df["is_adr_outlier"] = (df["adr"] > fence).astype(int)
record("R7b", f"Extreme ADR outliers (> {fence:.2f}, Q3 + 3*IQR)", df["is_adr_outlier"].sum(),
       "Kept for cancellation KPIs; excluded from price/revenue KPIs via is_adr_outlier flag")

record("R7c", "ADR equal to 0 (complimentary / free bookings)", (df["adr"] == 0).sum(),
       "Kept (legitimate); mentioned in the report")

# R8 --- consistency check: is_canceled must agree with reservation_status
expected = df["reservation_status"].isin(["Canceled", "No-Show"]).astype(int)
n = (expected != df["is_canceled"]).sum()
record("R8", "is_canceled disagrees with reservation_status (Canceled/No-Show)", n,
       "Checked only - is_canceled is the KPI source (no-shows count as cancelled)")

# R9 --- booking id + final column order
df.insert(0, "booking_id", range(1, len(df) + 1))
df["arrival_date"] = df["arrival_date"].dt.strftime("%Y-%m-%d")
cols = ["booking_id", "hotel", "is_canceled", "lead_time", "lead_time_bucket",
        "arrival_date", "arrival_date_year", "arrival_month_num", "arrival_year_month",
        "total_nights", "adults", "children", "babies", "total_guests", "country",
        "market_segment", "distribution_channel", "customer_type", "deposit_type",
        "is_repeated_guest", "previous_cancellations", "booking_changes", "adr",
        "is_zero_night", "is_adr_outlier", "reservation_status",
        "total_of_special_requests", "required_car_parking_spaces", "days_in_waiting_list"]
df = df[cols].rename(columns={"arrival_date_year": "arrival_year"})

for p in (CLEAN, LOG, REPORT):
    p.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(CLEAN, index=False)
pd.DataFrame(log, columns=["rule_id", "issue", "rows_affected", "action"]).to_csv(LOG, index=False)

n_clean = len(df)
cancel_rate = df["is_canceled"].mean() * 100

# ---- auto-generated report -------------------------------------------------
lines = [
    "# Data Quality Report",
    "",
    "_Auto-generated by `python/01_clean_data.py`. Add your own commentary under each section._",
    "",
    "## 1. Summary",
    "",
    f"| Item | Value |", "|---|---|",
    f"| Raw rows | {n_raw:,} |",
    f"| Rows after cleaning | {n_clean:,} |",
    f"| Rows removed | {n_raw - n_clean:,} ({(n_raw - n_clean) / n_raw * 100:.1f}%) |",
    f"| Overall cancellation rate (cleaned data) | {cancel_rate:.2f}% |",
    "",
    "## 2. Issues found and how each was handled",
    "",
    "| Rule | Issue | Rows affected | Action |", "|---|---|---:|---|",
]
for rid, issue, n, action in log:
    lines.append(f"| {rid} | {issue} | {n:,} | {action} |")
lines += [
    "",
    "## 3. Why these decisions were made",
    "",
    "- **Duplicates dropped:** identical rows across all columns are almost certainly repeated entries, "
    "and they would inflate booking counts.",
    "- **Zero-guest and negative-price rows dropped:** these are impossible values, not real bookings.",
    "- **Zero-night stays and ADR outliers kept but flagged:** they are real bookings, so they belong in "
    "cancellation rates, but they would distort stay-length and revenue figures.",
    "- **Missing country set to 'Unknown':** removing these rows would bias country-level results.",
    "- **No-shows count as cancelled:** the dataset itself marks no-shows with `is_canceled = 1`.",
    "",
    "## 4. Limitations",
    "",
    "- The data covers two hotels in Portugal (July 2015 - August 2017) and may not generalise.",
    "- Cancellation here is by arrival month, not by the date the cancellation happened.",
    "",
    "## 5. Reconciliation of record counts",
    "",
    "Fill in after loading (see `sql/06_reconciliation.sql`):",
    "",
    "| Stage | Row count |", "|---|---:|",
    f"| Raw CSV | {n_raw:,} |",
    f"| Clean CSV (Python output) | {n_clean:,} |",
    "| Oracle `STG_HOTEL_BOOKINGS` | _fill in_ |",
    "| Oracle `FACT_BOOKINGS` | _fill in_ |",
    "| Power BI (Total Bookings card) | _fill in_ |",
]
REPORT.write_text("\n".join(lines), encoding="utf-8")
print(f"\nClean rows: {n_clean:,} | cancellation rate {cancel_rate:.2f}%")
print(f"Wrote {CLEAN}\nWrote {LOG}\nWrote {REPORT}")
