"""
02_analysis.py
Computes the project KPIs in pandas (the "Python side" of the 3-way reconciliation),
saves tables to outputs/ and charts to screenshots/, and writes a key-numbers draft
to docs/insights_key_numbers.md. You write the actual insights/recommendations yourself.

Run:  python python/02_analysis.py
"""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
df = pd.read_csv(ROOT / "data" / "processed" / "hotel_bookings_clean.csv")
OUT, SHOTS = ROOT / "outputs", ROOT / "screenshots"
OUT.mkdir(exist_ok=True)
SHOTS.mkdir(exist_ok=True)


def rate_table(by):
    g = df.groupby(by).agg(total_bookings=("booking_id", "count"),
                           cancelled_bookings=("is_canceled", "sum")).reset_index()
    g["cancellation_rate_pct"] = (g["cancelled_bookings"] / g["total_bookings"] * 100).round(2)
    return g


overall = df["is_canceled"].mean() * 100
monthly = rate_table("arrival_year_month").sort_values("arrival_year_month")
channel = rate_table("market_segment").sort_values("cancellation_rate_pct", ascending=False)
bucket_order = ["0-7 days", "8-30 days", "31-90 days", "91-180 days", "181-365 days", "365+ days"]
lead = rate_table("lead_time_bucket").set_index("lead_time_bucket").loc[
    [b for b in bucket_order if b in df["lead_time_bucket"].unique()]].reset_index()
hotel = rate_table("hotel")
deposit = rate_table("deposit_type").sort_values("cancellation_rate_pct", ascending=False)

countries = rate_table("country")
countries = countries[countries["total_bookings"] >= 500].sort_values(
    "cancellation_rate_pct", ascending=False)

# High-risk profile: combos with enough volume, ranked by cancellation rate
profile = (df.groupby(["lead_time_bucket", "deposit_type", "market_segment"])
           .agg(total_bookings=("booking_id", "count"), cancelled_bookings=("is_canceled", "sum"))
           .reset_index())
profile["cancellation_rate_pct"] = (profile["cancelled_bookings"] / profile["total_bookings"] * 100).round(2)
profile = profile[profile["total_bookings"] >= 200].sort_values("cancellation_rate_pct", ascending=False)

# Revenue at risk (cancelled bookings, valid nights and normal ADR only)
valid = df[(df["is_canceled"] == 1) & (df["is_zero_night"] == 0) & (df["is_adr_outlier"] == 0)]
revenue_at_risk = float((valid["adr"] * valid["total_nights"]).sum())

for name, t in {"python_monthly_cancellation": monthly, "python_channel_cancellation": channel,
                "python_leadtime_cancellation": lead, "python_hotel_cancellation": hotel,
                "python_deposit_cancellation": deposit, "python_country_cancellation": countries,
                "python_high_risk_profiles": profile}.items():
    t.to_csv(OUT / f"{name}.csv", index=False)

# ---- charts ------------------------------------------------------------------
plt.figure(figsize=(10, 4))
plt.plot(monthly["arrival_year_month"], monthly["cancellation_rate_pct"], marker="o")
plt.xticks(rotation=60, fontsize=8)
plt.ylabel("Cancellation rate (%)")
plt.title("Cancellation rate by arrival month")
plt.tight_layout()
plt.savefig(SHOTS / "python_monthly_cancellation.png", dpi=150)
plt.close()

plt.figure(figsize=(8, 4))
plt.bar(lead["lead_time_bucket"], lead["cancellation_rate_pct"])
plt.ylabel("Cancellation rate (%)")
plt.title("Cancellation rate by booking lead time")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(SHOTS / "python_leadtime_cancellation.png", dpi=150)
plt.close()

# ---- key numbers file (facts only; you write the story) -----------------------
top = profile.iloc[0] if len(profile) else None
md = [
    "# Key numbers (auto-generated)",
    "",
    "Use these as the evidence for `docs/insights_summary.md`. Re-check each one in Power BI.",
    "",
    f"- Total bookings (clean): **{len(df):,}**",
    f"- Overall cancellation rate: **{overall:.2f}%**",
    f"- Highest-rate month: **{monthly.loc[monthly.cancellation_rate_pct.idxmax(), 'arrival_year_month']}** "
    f"({monthly.cancellation_rate_pct.max():.2f}%); lowest: "
    f"**{monthly.loc[monthly.cancellation_rate_pct.idxmin(), 'arrival_year_month']}** "
    f"({monthly.cancellation_rate_pct.min():.2f}%)",
    f"- Highest-rate market segment: **{channel.iloc[0]['market_segment']}** ({channel.iloc[0]['cancellation_rate_pct']:.2f}%)",
    f"- Highest-rate lead-time bucket: **{lead.loc[lead.cancellation_rate_pct.idxmax(), 'lead_time_bucket']}** "
    f"({lead.cancellation_rate_pct.max():.2f}%)",
    f"- Highest-rate deposit type: **{deposit.iloc[0]['deposit_type']}** ({deposit.iloc[0]['cancellation_rate_pct']:.2f}%)",
    f"- Estimated revenue at risk from cancellations: **{revenue_at_risk:,.0f}** (sum of ADR x nights)",
]
if top is not None:
    md.append(f"- Highest-risk profile (>=200 bookings): **{top['lead_time_bucket']} / {top['deposit_type']} / "
              f"{top['market_segment']}** -> {top['cancellation_rate_pct']:.2f}% of {int(top['total_bookings']):,} bookings")
(ROOT / "docs" / "insights_key_numbers.md").write_text("\n".join(md), encoding="utf-8")
print("\n".join(md))
print("\nSaved tables to outputs/ and charts to screenshots/")
