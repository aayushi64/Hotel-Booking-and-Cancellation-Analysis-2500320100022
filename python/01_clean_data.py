"""
01_clean_data.py
Cleans data/raw/hotel_bookings.csv and writes:
  data/processed/hotel_bookings_clean.csv   -> loaded into Oracle / analytics
  data/processed/removed_rows.csv           -> all dropped rows with removal reason
  outputs/data_quality_log.csv              -> one row per rule: rows affected + rule_applied
  docs/data_quality_report.md               -> auto-filled report (edit/extend it)

Run from the project root:  python python/01_clean_data.py
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "hotel_bookings.csv"
CLEAN = ROOT / "data" / "processed" / "hotel_bookings_clean.csv"
REMOVED = ROOT / "data" / "processed" / "removed_rows.csv"
LOG = ROOT / "outputs" / "data_quality_log.csv"
REPORT = ROOT / "docs" / "data_quality_report.md"

MONTHS = {
    m: i
    for i, m in enumerate(
        [
            "January",
            "February",
            "March",
            "April",
            "May",
            "June",
            "July",
            "August",
            "September",
            "October",
            "November",
            "December",
        ],
        start=1,
    )
}

log = []  # (rule_id, issue, rows_affected, rule_applied)
removed_frames = []


def record(rule_id, issue, n, rule_applied):
    log.append((rule_id, issue, int(n), rule_applied))
    print(f"[{rule_id}] {issue}: {int(n):,} rows -> {rule_applied}")


def collect_removed(frame, mask, reason):
    if mask.any():
        dropped = frame.loc[mask].copy()
        dropped["removal_reason"] = reason
        removed_frames.append(dropped)


df = pd.read_csv(RAW)  # 'NULL' strings are read as missing values by pandas
n_raw = len(df)
print(f"Raw rows: {n_raw:,}")

# R1 --- tidy text columns
for col in [c for c in df.columns if not pd.api.types.is_numeric_dtype(df[c])]:
    df[col] = df[col].str.strip()

# Check exact duplicates BEFORE dropping agent and company
dup_mask = df.duplicated(keep="first")
n_dups = int(dup_mask.sum())
collect_removed(df, dup_mask, "exact_duplicate_before_dropping_agent_company")
df = df.loc[~dup_mask].reset_index(drop=True)
record(
    "R1_dup",
    "Exact duplicate booking rows (checked before dropping agent/company)",
    n_dups,
    "Dropped duplicates (first occurrence kept) prior to dropping agent/company",
)

# R2 --- missing values (individual columns, no double-counting)
n_country = df["country"].isna().sum()
df["country"] = df["country"].fillna("Unknown")
record("R2a", "Missing country", n_country, "Filled with 'Unknown' (rows kept)")

n_children = df["children"].isna().sum()
df["children"] = df["children"].fillna(0).astype(int)
record("R2b", "Missing children count", n_children, "Filled with 0")

n_agent = df["agent"].isna().sum()
record(
    "R2c",
    "Missing agent values (individual column count)",
    n_agent,
    "Counted independently; agent column dropped (not used by any KPI)",
)

n_company = df["company"].isna().sum()
record(
    "R2d",
    "Missing company values (individual column count)",
    n_company,
    "Counted independently; company column dropped (not used by any KPI)",
)

df = df.drop(columns=["agent", "company"])

# R3 --- impossible guest count
guests = df["adults"] + df["children"] + df["babies"]
mask_guests = guests == 0
collect_removed(df, mask_guests, "zero_guests")
record("R3", "Bookings with zero guests", mask_guests.sum(), "Dropped (invalid booking) and logged to removed_rows.csv")
df = df.loc[~mask_guests].reset_index(drop=True)

# R4 --- negative price
mask_adr = df["adr"] < 0
collect_removed(df, mask_adr, "negative_adr")
record("R4", "Negative ADR (average daily rate)", mask_adr.sum(), "Dropped (impossible price) and logged to removed_rows.csv")
df = df.loc[~mask_adr].reset_index(drop=True)

# R5 --- derived columns
df["total_nights"] = df["stays_in_weekend_nights"] + df["stays_in_week_nights"]
df["total_guests"] = df["adults"] + df["children"] + df["babies"]
df["arrival_month_num"] = df["arrival_date_month"].map(MONTHS)
df["arrival_date"] = pd.to_datetime(
    dict(
        year=df["arrival_date_year"],
        month=df["arrival_month_num"],
        day=df["arrival_date_day_of_month"],
    )
)
df["arrival_year_month"] = df["arrival_date"].dt.strftime("%Y-%m")
bins = [-1, 7, 30, 90, 180, 365, 10_000]
labels = ["0-7 days", "8-30 days", "31-90 days", "91-180 days", "181-365 days", "365+ days"]
df["lead_time_bucket"] = pd.cut(df["lead_time"], bins=bins, labels=labels).astype(str)

# R6 --- flags (rows are KEPT; KPIs that need them filter on the flag)
df["is_zero_night"] = (df["total_nights"] == 0).astype(int)
record(
    "R6a",
    "Zero-night stays",
    df["is_zero_night"].sum(),
    "Kept for cancellation KPIs; excluded from night/revenue KPIs via is_zero_night flag",
)

q1, q3 = df["adr"].quantile([0.25, 0.75])
fence = q3 + 3 * (q3 - q1)
df["is_adr_outlier"] = (df["adr"] > fence).astype(int)
record(
    "R6b",
    f"Extreme ADR outliers (> {fence:.2f}, Q3 + 3*IQR)",
    df["is_adr_outlier"].sum(),
    "Kept for cancellation KPIs; excluded from price/revenue KPIs via is_adr_outlier flag",
)

record(
    "R6c",
    "ADR equal to 0 (complimentary / free bookings)",
    (df["adr"] == 0).sum(),
    "Kept (legitimate); mentioned in the report",
)

# R7 --- consistency check: is_canceled must agree with reservation_status
expected = df["reservation_status"].isin(["Canceled", "No-Show"]).astype(int)
n_mismatch = (expected != df["is_canceled"]).sum()
record(
    "R7",
    "is_canceled disagrees with reservation_status (Canceled/No-Show)",
    n_mismatch,
    "Checked only - is_canceled is the KPI source (no-shows count as cancelled)",
)

# R8 --- booking id + final column order
df.insert(0, "booking_id", range(1, len(df) + 1))
df["arrival_date"] = df["arrival_date"].dt.strftime("%Y-%m-%d")
cols = [
    "booking_id",
    "hotel",
    "is_canceled",
    "lead_time",
    "lead_time_bucket",
    "arrival_date",
    "arrival_date_year",
    "arrival_month_num",
    "arrival_year_month",
    "total_nights",
    "adults",
    "children",
    "babies",
    "total_guests",
    "country",
    "market_segment",
    "distribution_channel",
    "customer_type",
    "deposit_type",
    "is_repeated_guest",
    "previous_cancellations",
    "booking_changes",
    "adr",
    "is_zero_night",
    "is_adr_outlier",
    "reservation_status",
    "total_of_special_requests",
    "required_car_parking_spaces",
    "days_in_waiting_list",
]
df = df[cols].rename(columns={"arrival_date_year": "arrival_year"})

for p in (CLEAN, REMOVED, LOG, REPORT):
    p.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(CLEAN, index=False)

if removed_frames:
    removed_df = pd.concat(removed_frames, ignore_index=True)
else:
    removed_df = pd.DataFrame(columns=list(RAW.read_text().splitlines()[0].split(",")) + ["removal_reason"])
removed_df.to_csv(REMOVED, index=False)

pd.DataFrame(log, columns=["rule_id", "issue", "rows_affected", "rule_applied"]).to_csv(LOG, index=False)

n_clean = len(df)
cancel_rate = df["is_canceled"].mean() * 100

lines = [
    "# Data Quality Report",
    "",
    "_Auto-generated by `python/01_clean_data.py`. Add your own commentary under each section._",
    "",
    "## 1. Summary",
    "",
    "| Item | Value |",
    "|---|---|",
    f"| Raw rows | {n_raw:,} |",
    f"| Rows after cleaning | {n_clean:,} |",
    f"| Rows removed | {n_raw - n_clean:,} ({(n_raw - n_clean) / n_raw * 100:.1f}%) |",
    f"| Removed rows archive | `{REMOVED.relative_to(ROOT)}` ({len(removed_df):,} rows) |",
    f"| Overall cancellation rate (cleaned data) | {cancel_rate:.2f}% |",
    "",
    "## 2. Issues found and how each was handled",
    "",
    "| Rule | Issue | Rows affected | Rule applied |",
    "|---|---|---:|---|",
]
for rid, issue, n, rule_applied in log:
    lines.append(f"| {rid} | {issue} | {n:,} | {rule_applied} |")
lines += [
    "",
    "## 3. Why these decisions were made",
    "",
    "- **Duplicates checked before dropping agent/company:** duplicate rows are identified on the raw booking attributes before dropping administrative columns, then removed so booking counts are not inflated.",
    "- **Zero-guest and negative-price rows dropped and saved:** impossible rows are removed from the clean dataset and archived in `removed_rows.csv` with their removal reason.",
    "- **Zero-night stays and ADR outliers kept but flagged:** they are real bookings, so they belong in cancellation rates, but they are flagged for stay-length and revenue filtering.",
    "- **Missing country set to 'Unknown':** removing these rows would bias country-level results.",
    "- **No-shows count as cancelled:** the dataset itself marks no-shows with `is_canceled = 1`.",
    "",
    "## 4. Limitations",
    "",
    "- The data covers two hotels in Portugal (July 2015 - August 2017) and may not generalise.",
    "- Cancellation here is by arrival month (`arrival_year_month`), while `reservation_status_date` records the status change date.",
    "",
    "## 5. Reconciliation of record counts",
    "",
    "Fill in after loading (or record as not executed if Oracle was not run):",
    "",
    "| Stage | Row count |",
    "|---|---:|",
    f"| Raw CSV | {n_raw:,} |",
    f"| Clean CSV (Python output) | {n_clean:,} |",
    "| Oracle `STG_HOTEL_BOOKINGS` | _fill in_ |",
    "| Oracle `FACT_BOOKINGS` | _fill in_ |",
    "| Power BI (Total Bookings card) | _fill in_ |",
]
REPORT.write_text("\n".join(lines), encoding="utf-8")
print(f"\nClean rows: {n_clean:,} | Removed rows: {len(removed_df):,} | cancellation rate {cancel_rate:.2f}%")
print(f"Wrote {CLEAN}\nWrote {REMOVED}\nWrote {LOG}\nWrote {REPORT}")