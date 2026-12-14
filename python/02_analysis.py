from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

# --- Paths & Setup ---
DATA_PATH = Path("data/processed/hotel_bookings_clean.csv")
CHART_DIR = Path("screenshots")
CHART_DIR.mkdir(parents=True, exist_ok=True)

plt.style.use("seaborn-v0_8-whitegrid")

# --- Load Clean Data ---
df = pd.read_csv(DATA_PATH)

if "arrival_year_month" not in df.columns:
    df["arrival_date"] = pd.to_datetime(df["arrival_date"], errors="coerce")
    df["arrival_year_month"] = df["arrival_date"].dt.to_period("M").astype(str)

# --- Core KPIs Verification ---
total_clean_bookings = len(df)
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

# --- Chart 1: Monthly Cancellation Trend ---
sort_cols = [c for c in ["arrival_year", "arrival_month_num"] if c in df.columns]
group_cols = ["arrival_year_month"] + [c for c in sort_cols if c not in ["arrival_year_month"]]

monthly_stats = (
    df.groupby(group_cols, as_index=False)
    .agg(
        total_bookings=("is_canceled", "count"),
        canceled_bookings=("is_canceled", "sum"),
        cancellation_rate=("is_canceled", lambda s: float(s.mean() * 100)),
    )
    .sort_values(sort_cols if sort_cols else ["arrival_year_month"])
)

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

# --- Chart 2: Lead-Time Cancellation Analysis ---
if "lead_time_bucket" not in df.columns:
    df["lead_time_bucket"] = pd.cut(
        df["lead_time"],
        bins=[-1, 7, 30, 90, 180, 365, 10000],
        labels=["0-7d", "8-30d", "31-90d", "91-180d", "181-365d", "365d+"],
    )

lead_stats = (
    df.groupby("lead_time_bucket", observed=False, as_index=False)["is_canceled"]
    .mean()
    .assign(cancellation_rate=lambda d: d["is_canceled"] * 100)
)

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

# --- Chart 3: Market-Segment Cancellation Chart ---
segment_stats = (
    df.groupby("market_segment", as_index=False)
    .agg(
        bookings=("is_canceled", "count"),
        cancellation_rate=("is_canceled", lambda s: float(s.mean() * 100)),
    )
    .sort_values("cancellation_rate", ascending=True)
)

fig, ax = plt.subplots(figsize=(9, 5))
ax.barh(segment_stats["market_segment"], segment_stats["cancellation_rate"])
ax.set_title("Cancellation Rate by Market Segment (%)")
ax.set_xlabel("Cancellation Rate (%)")
ax.set_ylabel("Market Segment")
plt.tight_layout()
fig.savefig(CHART_DIR / "python_market_segment_cancellation.png", dpi=300)
plt.close(fig)

# --- Chart 4: Deposit-Type Cancellation Chart ---
deposit_stats = (
    df.groupby("deposit_type", as_index=False)
    .agg(
        bookings=("is_canceled", "count"),
        cancellation_rate=("is_canceled", lambda s: float(s.mean() * 100)),
    )
    .sort_values("cancellation_rate", ascending=False)
)

fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(deposit_stats["deposit_type"], deposit_stats["cancellation_rate"])
ax.set_title("Cancellation Rate by Deposit Type (%)")
ax.set_xlabel("Deposit Type")
ax.set_ylabel("Cancellation Rate (%)")
plt.tight_layout()
fig.savefig(CHART_DIR / "python_deposit_type_cancellation.png", dpi=300)
plt.close(fig)

print("All 4 charts saved to:", CHART_DIR.resolve())