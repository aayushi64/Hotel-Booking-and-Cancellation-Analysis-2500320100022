from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

# --- Paths & Setup ---
ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "processed" / "hotel_bookings_clean.csv"
CHART_DIR = ROOT / "screenshots"
OUT_DIR = ROOT / "outputs"
DOCS_DIR = ROOT / "docs"

CHART_DIR.mkdir(parents=True, exist_ok=True)
OUT_DIR.mkdir(parents=True, exist_ok=True)
DOCS_DIR.mkdir(parents=True, exist_ok=True)

plt.style.use("seaborn-v0_8-whitegrid")

# --- Load Clean Data ---
df = pd.read_csv(DATA_PATH)

if "arrival_year_month" not in df.columns:
    df["arrival_date"] = pd.to_datetime(df["arrival_date"], errors="coerce")
    df["arrival_year_month"] = df["arrival_date"].dt.to_period("M").astype(str)

# --- Core KPIs Verification ---
total_clean_bookings = len(df)
total_cancelled_bookings = int(df["is_canceled"].sum())
overall_cancel_rate = float(df["is_canceled"].mean() * 100)

# Revenue at Risk: ADR * total_nights for canceled bookings,
# excluding zero-night stays & flagged ADR outliers
rev_mask = df["is_canceled"] == 1
if "is_zero_night" in df.columns:
    rev_mask = rev_mask & (df["is_zero_night"] == 0)
else:
    rev_mask = rev_mask & (df["total_nights"] > 0)

if "is_adr_outlier" in df.columns:
    rev_mask = rev_mask & (df["is_adr_outlier"] == 0)
else:
    rev_mask = rev_mask & (df["adr"] > 0) & (df["adr"] <= 5000)

canceled_df = df.loc[rev_mask].copy()
canceled_df["revenue_at_risk"] = canceled_df["adr"] * canceled_df["total_nights"]
revenue_at_risk_total = float(canceled_df["revenue_at_risk"].sum())

print("=== CORE KPIs ===")
print(f"Clean Bookings: {total_clean_bookings:,}")
print(f"Cancellation Rate: {overall_cancel_rate:.2f}%")
print(f"Revenue at Risk: {revenue_at_risk_total:,.2f}")

# --- 1. Monthly Cancellation Table & Chart ---
sort_cols = [c for c in ["arrival_year", "arrival_month_num"] if c in df.columns]
group_cols = ["arrival_year_month"] + [c for c in sort_cols if c not in ["arrival_year_month"]]

monthly_stats = (
    df.groupby(group_cols, as_index=False)
    .agg(
        total_bookings=("is_canceled", "count"),
        cancelled_bookings=("is_canceled", "sum"),
        cancellation_rate=("is_canceled", lambda s: round(float(s.mean() * 100), 2)),
    )
    .sort_values(sort_cols if sort_cols else ["arrival_year_month"])
)
monthly_stats.to_csv(OUT_DIR / "python_monthly_cancellation.csv", index=False)

fig, ax = plt.subplots(figsize=(11, 5))
ax.plot(
    monthly_stats["arrival_year_month"],
    monthly_stats["cancellation_rate"],
    marker="o",
    linewidth=2,
)
ax.set_title("Monthly Hotel Booking Cancellation Rate (%)")
ax.set_xlabel("Arrival Month")
ax.set_ylabel("Cancellation Rate (%)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
fig.savefig(CHART_DIR / "python_monthly_cancellation.png", dpi=300)
plt.close(fig)

# --- 2. Lead-Time Cancellation Table & Chart ---
if "lead_time_bucket" not in df.columns:
    df["lead_time_bucket"] = pd.cut(
        df["lead_time"],
        bins=[-1, 7, 30, 90, 180, 365, 10000],
        labels=["0-7 days", "8-30 days", "31-90 days", "91-180 days", "181-365 days", "365+ days"],
    ).astype(str)

lead_order = ["0-7 days", "8-30 days", "31-90 days", "91-180 days", "181-365 days", "365+ days"]
lead_stats = (
    df.groupby("lead_time_bucket", observed=False, as_index=False)
    .agg(
        total_bookings=("is_canceled", "count"),
        cancelled_bookings=("is_canceled", "sum"),
        cancellation_rate=("is_canceled", lambda s: round(float(s.mean() * 100), 2)),
    )
)
lead_stats["_order"] = lead_stats["lead_time_bucket"].apply(
    lambda x: lead_order.index(x) if x in lead_order else 999
)
lead_stats = lead_stats.sort_values("_order").drop(columns=["_order"])
lead_stats.to_csv(OUT_DIR / "python_leadtime_cancellation.csv", index=False)

fig, ax = plt.subplots(figsize=(9, 5))
ax.bar(
    lead_stats["lead_time_bucket"].astype(str),
    lead_stats["cancellation_rate"],
)
ax.set_title("Cancellation Rate by Lead Time Bucket")
ax.set_xlabel("Lead Time Bucket")
ax.set_ylabel("Cancellation Rate (%)")
plt.xticks(rotation=25, ha="right")
plt.tight_layout()
fig.savefig(CHART_DIR / "python_leadtime_cancellation.png", dpi=300)
plt.close(fig)

# --- 3. Market-Segment & Channel Tables + Chart (Exclude "Undefined") ---
seg_clean = df[df["market_segment"] != "Undefined"]

segment_stats = (
    seg_clean.groupby("market_segment", as_index=False)
    .agg(
        total_bookings=("is_canceled", "count"),
        cancelled_bookings=("is_canceled", "sum"),
        cancellation_rate=("is_canceled", lambda s: round(float(s.mean() * 100), 2)),
    )
    .sort_values("cancellation_rate", ascending=True)
)
segment_stats.to_csv(OUT_DIR / "python_market_segment_cancellation.csv", index=False)

if "distribution_channel" in df.columns:
    channel_stats = (
        df.groupby("distribution_channel", as_index=False)
        .agg(
            total_bookings=("is_canceled", "count"),
            cancelled_bookings=("is_canceled", "sum"),
            cancellation_rate=("is_canceled", lambda s: round(float(s.mean() * 100), 2)),
        )
        .sort_values("total_bookings", ascending=False)
    )
    channel_stats.to_csv(OUT_DIR / "python_channel_cancellation.csv", index=False)

if "country" in df.columns:
    country_stats = (
        df.groupby("country", as_index=False)
        .agg(
            total_bookings=("is_canceled", "count"),
            cancelled_bookings=("is_canceled", "sum"),
            cancellation_rate=("is_canceled", lambda s: round(float(s.mean() * 100), 2)),
        )
        .sort_values("total_bookings", ascending=False)
    )
    country_stats.to_csv(OUT_DIR / "python_country_cancellation.csv", index=False)

fig, ax = plt.subplots(figsize=(9, 5))
ax.barh(segment_stats["market_segment"], segment_stats["cancellation_rate"])
ax.set_title("Cancellation Rate by Market Segment (%)")
ax.set_xlabel("Cancellation Rate (%)")
ax.set_ylabel("Market Segment")
plt.tight_layout()
fig.savefig(CHART_DIR / "python_market_segment_cancellation.png", dpi=300)
plt.close(fig)

# --- 4. Deposit-Type Cancellation Table & Chart ---
deposit_stats = (
    df.groupby("deposit_type", as_index=False)
    .agg(
        total_bookings=("is_canceled", "count"),
        cancelled_bookings=("is_canceled", "sum"),
        cancellation_rate=("is_canceled", lambda s: round(float(s.mean() * 100), 2)),
    )
    .sort_values("cancellation_rate", ascending=False)
)
deposit_stats.to_csv(OUT_DIR / "python_deposit_cancellation.csv", index=False)

fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(deposit_stats["deposit_type"], deposit_stats["cancellation_rate"])
ax.set_title("Cancellation Rate by Deposit Type (%)")
ax.set_xlabel("Deposit Type")
ax.set_ylabel("Cancellation Rate (%)")
plt.tight_layout()
fig.savefig(CHART_DIR / "python_deposit_type_cancellation.png", dpi=300)
plt.close(fig)

# --- 5. High-Risk Profiles Table ---
high_risk_stats = (
    seg_clean.groupby(["lead_time_bucket", "deposit_type", "market_segment"], as_index=False)
    .agg(
        total_bookings=("is_canceled", "count"),
        cancelled_bookings=("is_canceled", "sum"),
        cancellation_rate=("is_canceled", lambda s: round(float(s.mean() * 100), 2)),
    )
)
high_risk_stats = high_risk_stats[high_risk_stats["total_bookings"] >= 50].sort_values(
    ["cancellation_rate", "total_bookings"], ascending=[False, False]
)
high_risk_stats.to_csv(OUT_DIR / "python_high_risk_profiles.csv", index=False)

# --- 6. Generate docs/insights_key_numbers.md ---
non_ref_rows = deposit_stats[deposit_stats["deposit_type"] == "Non Refund"]
non_ref_rate = float(non_ref_rows["cancellation_rate"].iloc[0]) if len(non_ref_rows) else 0.0
non_ref_n = int(non_ref_rows["total_bookings"].iloc[0]) if len(non_ref_rows) else 0

r_181_365 = lead_stats[lead_stats["lead_time_bucket"] == "181-365 days"]
r_365_plus = lead_stats[lead_stats["lead_time_bucket"] == "365+ days"]

rate_181_365 = float(r_181_365["cancellation_rate"].iloc[0]) if len(r_181_365) else 0.0
n_181_365 = int(r_181_365["total_bookings"].iloc[0]) if len(r_181_365) else 0

rate_365_plus = float(r_365_plus["cancellation_rate"].iloc[0]) if len(r_365_plus) else 0.0
n_365_plus = int(r_365_plus["total_bookings"].iloc[0]) if len(r_365_plus) else 0

top_month = monthly_stats.sort_values("cancellation_rate", ascending=False).iloc[0]

insights_text = f"""# Key Analytical Numbers & Tidied Insights

## Core KPIs
- **Clean Bookings:** {total_clean_bookings:,}
- **Cancelled Bookings:** {total_cancelled_bookings:,}
- **Overall Cancellation Rate:** {overall_cancel_rate:.2f}%
- **Revenue at Risk:** {revenue_at_risk_total:,.2f} (`ADR × total_nights` for canceled bookings, excluding zero-night stays and flagged ADR outliers)

## Headline Insights
- **Headline Driver — Deposit Type (`Non Refund`):** Deposit type is the headline cancellation driver, with `Non Refund` bookings recording a **{non_ref_rate:.2f}%** cancellation rate across **n = {non_ref_n:,}** bookings.
- **Lead-Time Nuance (`365+ days` vs `181-365 days`):** The `365+ days` bucket contains only **{n_365_plus:,}** bookings (**{rate_365_plus:.2f}%** cancellation rate) and is nearly tied with `181-365 days` (**{rate_181_365:.2f}%** across **{n_181_365:,}** bookings).
- **Market Segment Hygiene:** The `"Undefined"` segment (2 bookings) is excluded from market segment analysis so segment comparisons reflect substantive channels.
- **Peak Monthly Cancellation Rate:** **{top_month['arrival_year_month']}** had the highest monthly cancellation rate at **{float(top_month['cancellation_rate']):.2f}%**.

## Exported CSV Tables (`outputs/`)
- `outputs/python_monthly_cancellation.csv`
- `outputs/python_leadtime_cancellation.csv`
- `outputs/python_market_segment_cancellation.csv`
- `outputs/python_channel_cancellation.csv`
- `outputs/python_country_cancellation.csv`
- `outputs/python_deposit_cancellation.csv`
- `outputs/python_high_risk_profiles.csv`
"""

(DOCS_DIR / "insights_key_numbers.md").write_text(insights_text.strip() + "\n", encoding="utf-8")

print("All 4 charts saved to:", CHART_DIR.resolve())
print("Exported CSVs to:", OUT_DIR.resolve())
print("Wrote insights to:", (DOCS_DIR / "insights_key_numbers.md").resolve())