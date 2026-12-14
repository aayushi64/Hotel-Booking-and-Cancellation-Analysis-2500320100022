import pandas as pd
import plotly.express as px
import streamlit as st

# ======================================
# PAGE CONFIG & COHESIVE DARK THEME CSS
# ======================================
st.set_page_config(
    page_title="Hotel Booking & Cancellation Analysis",
    page_icon="🏨",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.3rem;
            padding-bottom: 2.5rem;
        }
        div[data-testid="stMetric"] {
            background-color: #161b22;
            border: 1px solid #30363d;
            padding: 16px 18px;
            border-radius: 12px;
            box-shadow: 0 2px 6px rgba(0, 0, 0, 0.35);
        }
        div[data-testid="stMetric"] label {
            color: #9ba3b4 !important;
            font-size: 0.9rem !important;
            font-weight: 500 !important;
        }
        div[data-testid="stMetric"] div[data-testid="stMetricValue"] {
            color: #f8fafc !important;
            font-size: 1.8rem !important;
            font-weight: 700 !important;
        }
        .section-banner {
            background: linear-gradient(90deg, rgba(56,189,248,0.12), rgba(15,23,42,0.4));
            border-left: 4px solid #38bdf8;
            padding: 10px 14px;
            border-radius: 6px;
            margin-top: 0.6rem;
            margin-bottom: 0.8rem;
            font-weight: 600;
            color: #e2e8f0;
        }
        .status-strip {
            background-color: #161b22;
            border: 1px solid #30363d;
            border-radius: 8px;
            padding: 8px 14px;
            margin-bottom: 1rem;
            color: #cbd5e1;
            font-size: 0.9rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

DATA_PATH = "data/processed/hotel_bookings_clean.csv"
PLOT_TEMPLATE = "plotly_dark"


@st.cache_data
def load_data(path: str) -> pd.DataFrame:
    data = pd.read_csv(path)
    if "arrival_date" in data.columns:
        data["arrival_date_dt"] = pd.to_datetime(
            data["arrival_date"], errors="coerce"
        )
    data["booking_revenue"] = data["adr"] * data["total_nights"]
    return data


def style_fig(fig, height: int = 400):
    fig.update_layout(
        template=PLOT_TEMPLATE,
        height=height,
        paper_bgcolor="rgba(22, 27, 34, 0.65)",
        plot_bgcolor="rgba(22, 27, 34, 0.65)",
        font=dict(color="#e6edf3", size=12),
        margin=dict(l=30, r=25, t=50, b=35),
        legend=dict(
            bgcolor="rgba(22, 27, 34, 0.8)",
            bordercolor="#30363d",
            borderwidth=1,
        ),
    )
    fig.update_xaxes(showgrid=True, gridcolor="#262d37", zeroline=False)
    fig.update_yaxes(showgrid=True, gridcolor="#262d37", zeroline=False)
    return fig


def calc_revenue_at_risk(frame: pd.DataFrame) -> float:
    mask = frame["is_canceled"] == 1
    if "is_zero_night" in frame.columns:
        mask = mask & (frame["is_zero_night"] == 0)
    if "is_adr_outlier" in frame.columns:
        mask = mask & (frame["is_adr_outlier"] == 0)
    return float(frame.loc[mask, "booking_revenue"].sum())


df = load_data(DATA_PATH)

# ======================================
# HEADER
# ======================================
st.title("🏨 Hotel Booking & Cancellation Intelligence Dashboard")
st.caption(
    "Complete analytics suite for booking demand, cancellation risk, hotel comparison, "
    "pricing (ADR), guest behavior, and live booking records."
)

# ======================================
# SIDEBAR FILTERS & QUICK CONTROLS
# ======================================
st.sidebar.header("🎛️ Dashboard Filters")

hotel_options = sorted(df["hotel"].dropna().unique())
hotel_filter = st.sidebar.multiselect(
    "🏨 Hotel Type",
    options=hotel_options,
    default=hotel_options,
)

segment_options = sorted(df["market_segment"].dropna().unique())
segment_filter = st.sidebar.multiselect(
    "📊 Market Segment",
    options=segment_options,
    default=segment_options,
)

deposit_options = sorted(df["deposit_type"].dropna().unique())
deposit_filter = st.sidebar.multiselect(
    "💰 Deposit Type",
    options=deposit_options,
    default=deposit_options,
)

lead_bucket_options = list(df["lead_time_bucket"].dropna().unique())
lead_bucket_filter = st.sidebar.multiselect(
    "⏳ Lead Time Bucket",
    options=lead_bucket_options,
    default=lead_bucket_options,
)

customer_options = sorted(df["customer_type"].dropna().unique())
customer_filter = st.sidebar.multiselect(
    "🧳 Customer Type",
    options=customer_options,
    default=customer_options,
)

year_options = sorted(df["arrival_year"].dropna().unique())
year_filter = st.sidebar.multiselect(
    "📅 Arrival Year",
    options=year_options,
    default=year_options,
)

st.sidebar.markdown("---")
st.sidebar.subheader("🧹 Data Quality Toggles")
exclude_zero_night = st.sidebar.checkbox("Exclude Zero-Night Stays", value=False)
exclude_adr_outlier = st.sidebar.checkbox("Exclude ADR Outliers", value=False)

df_filtered = df[
    df["hotel"].isin(hotel_filter)
    & df["market_segment"].isin(segment_filter)
    & df["deposit_type"].isin(deposit_filter)
    & df["lead_time_bucket"].isin(lead_bucket_filter)
    & df["customer_type"].isin(customer_filter)
    & df["arrival_year"].isin(year_filter)
].copy()

if exclude_zero_night and "is_zero_night" in df_filtered.columns:
    df_filtered = df_filtered[df_filtered["is_zero_night"] == 0]

if exclude_adr_outlier and "is_adr_outlier" in df_filtered.columns:
    df_filtered = df_filtered[df_filtered["is_adr_outlier"] == 0]

if df_filtered.empty:
    st.warning(
        "Selected filters ke liye koi record nahi mila. Kripya sidebar mein kam se kam ek option select karein."
    )
    st.stop()

pct_visible = (len(df_filtered) / len(df)) * 100
st.markdown(
    f'<div class="status-strip">🔎 Showing <b>{len(df_filtered):,}</b> of <b>{len(df):,}</b> bookings '
    f'(<b>{pct_visible:.1f}%</b> of dataset) across <b>{df_filtered["country"].nunique()}</b> countries.</div>',
    unsafe_allow_html=True,
)

# ======================================
# KPI CALCULATIONS
# ======================================
total_bookings = len(df_filtered)
cancelled_bookings = int(df_filtered["is_canceled"].sum())
cancel_rate = (cancelled_bookings / total_bookings) * 100 if total_bookings > 0 else 0.0

avg_adr = float(df_filtered["adr"].mean()) if df_filtered["adr"].notna().any() else 0.0
revenue_risk = calc_revenue_at_risk(df_filtered)
repeat_guest_rate = (
    float(df_filtered["is_repeated_guest"].mean()) * 100
    if df_filtered["is_repeated_guest"].notna().any()
    else 0.0
)
avg_lead_time = float(df_filtered["lead_time"].mean())
avg_nights = float(df_filtered["total_nights"].mean())
avg_guests = float(df_filtered["total_guests"].mean())

# ======================================
# KPI CARDS (ROW 1 & ROW 2)
# ======================================
r1_c1, r1_c2, r1_c3 = st.columns(3)
r1_c1.metric("Total Bookings", f"{total_bookings:,}")
r1_c2.metric("Cancelled Bookings", f"{cancelled_bookings:,}")
r1_c3.metric("Cancellation Rate", f"{cancel_rate:.2f}%")

r2_c1, r2_c2, r2_c3 = st.columns(3)
r2_c1.metric("Revenue at Risk (ADR × Nights)", f"{revenue_risk:,.0f}")
r2_c2.metric("Average ADR", f"{avg_adr:.2f}")
r2_c3.metric("Repeat Guest Rate", f"{repeat_guest_rate:.2f}%")

st.markdown("---")

# ======================================
# DYNAMIC EXECUTIVE & HIGH-RISK CALLOUTS
# ======================================
month_rates = (
    df_filtered.groupby("arrival_year_month")["is_canceled"].mean() * 100
)
peak_month = month_rates.idxmax() if not month_rates.empty else "N/A"
peak_month_rate = month_rates.max() if not month_rates.empty else 0.0

dep_rates = df_filtered.groupby("deposit_type")["is_canceled"].mean() * 100
top_risk_dep = dep_rates.idxmax() if not dep_rates.empty else "N/A"
top_risk_dep_rate = dep_rates.max() if not dep_rates.empty else 0.0

combo_all = (
    df_filtered.groupby(["lead_time_bucket", "deposit_type", "market_segment"], as_index=False)
    .agg(
        bookings=("booking_id", "count"),
        cancel_rate=("is_canceled", lambda s: s.mean() * 100),
    )
)
combo_sig = combo_all[combo_all["bookings"] >= 30].sort_values("cancel_rate", ascending=False)
if combo_sig.empty:
    combo_sig = combo_all.sort_values("cancel_rate", ascending=False)

top_combo = combo_sig.iloc[0]

ins_left, ins_right = st.columns(2)

with ins_left:
    st.success(
        f"""
        **📌 Live Executive Insights (Current Selection)**
        - **Filtered Cancellation Rate:** {cancel_rate:.2f}% ({cancelled_bookings:,} bookings)
        - **Peak Cancellation Month:** {peak_month} ({peak_month_rate:.2f}%)
        - **Highest Risk Deposit:** {top_risk_dep} ({top_risk_dep_rate:.2f}% cancel rate)
        - **Revenue at Risk (ADR × Nights):** {revenue_risk:,.0f}
        """
    )

with ins_right:
    st.warning(
        f"""
        **⚠️ Top High-Risk Profile (Min 30 Bookings)**
        - **Lead Time:** {top_combo['lead_time_bucket']}
        - **Deposit Type:** {top_combo['deposit_type']}
        - **Market Segment:** {top_combo['market_segment']}
        - **Cancellation Rate:** {top_combo['cancel_rate']:.2f}% ({int(top_combo['bookings']):,} bookings)
        """
    )

with st.expander("🎓 Key Takeaways & Actionable Recommendations (Viva / Presentation Notes)"):
    st.markdown(
        """
        - **Advance Bookings & Risk:** Longer lead times (`181–365 days` aur `365+ days`) mein cancellation exposure zyada hota hai because guest plans change over time.
        - **Meaningful High-Volume Segments:** Low-count niche categories ke bajay high-volume segments (jaise `Online TA` aur `Groups`) par business risk evaluation zyada practical hota hai.
        - **Revenue at Risk Formula:** `Revenue at Risk = sum(adr * total_nights)` for canceled bookings after excluding zero-night stays and ADR outliers.
        - **Data Cleaning Impact:** Sidebar ke *Exclude Zero-Night Stays* aur *Exclude ADR Outliers* toggles se data cleaning ka impact live compare kiya ja sakta hai.
        """
    )

st.markdown("---")

# ======================================
# 6 ORGANIZED TABS FOR DEEP ANALYSIS
# ======================================
tab_trends, tab_hotels, tab_segments, tab_revenue, tab_behavior, tab_risk = st.tabs(
    [
        "📈 Trends & Lead Time",
        "🏨 Hotel Comparison",
        "🌍 Segments & Geography",
        "💵 Revenue & Pricing",
        "🛏️ Stay & Guest Behavior",
        "🎯 Risk Matrix & Simulator",
    ]
)

# --------------------------------------
# TAB 1: TRENDS & LEAD TIME
# --------------------------------------
with tab_trends:
    monthly = (
        df_filtered.groupby(["arrival_year_month", "arrival_year", "arrival_month_num"], as_index=False)
        .agg(
            bookings=("booking_id", "count"),
            cancel_rate=("is_canceled", lambda s: s.mean() * 100),
            avg_adr=("adr", "mean"),
        )
        .sort_values(["arrival_year", "arrival_month_num"])
    )

    fig_month_cancel = px.line(
        monthly,
        x="arrival_year_month",
        y="cancel_rate",
        markers=True,
        title="Monthly Cancellation Rate (%)",
        labels={"arrival_year_month": "Year-Month", "cancel_rate": "Cancellation Rate (%)"},
    )
    fig_month_cancel.update_xaxes(tickangle=-35)
    st.plotly_chart(style_fig(fig_month_cancel, height=410), use_container_width=True)

    c1, c2 = st.columns(2)

    with c1:
        fig_month_vol = px.bar(
            monthly,
            x="arrival_year_month",
            y="bookings",
            title="Monthly Booking Volume",
            labels={"arrival_year_month": "Year-Month", "bookings": "Total Bookings"},
        )
        fig_month_vol.update_xaxes(tickangle=-35)
        st.plotly_chart(style_fig(fig_month_vol, height=390), use_container_width=True)

    with c2:
        lead_summary = (
            df_filtered.groupby("lead_time_bucket", as_index=False)
            .agg(
                bookings=("booking_id", "count"),
                cancel_rate=("is_canceled", lambda s: s.mean() * 100),
            )
        )
        fig_lead = px.bar(
            lead_summary,
            x="lead_time_bucket",
            y="cancel_rate",
            color="cancel_rate",
            color_continuous_scale="Tealrose",
            title="Cancellation Rate (%) by Lead Time Bucket",
            labels={"lead_time_bucket": "Lead Time Bucket", "cancel_rate": "Cancellation Rate (%)"},
        )
        fig_lead.update_xaxes(tickangle=-25)
        st.plotly_chart(style_fig(fig_lead, height=390), use_container_width=True)

# --------------------------------------
# TAB 2: HOTEL COMPARISON
# --------------------------------------
with tab_hotels:
    hotel_comp = (
        df_filtered.groupby("hotel", as_index=False)
        .agg(
            Total_Bookings=("booking_id", "count"),
            Cancelled_Bookings=("is_canceled", "sum"),
            Cancellation_Rate=("is_canceled", lambda s: s.mean() * 100),
            Avg_ADR=("adr", "mean"),
            Avg_Lead_Time=("lead_time", "mean"),
            Avg_Nights=("total_nights", "mean"),
            Repeat_Guest_Pct=("is_repeated_guest", lambda s: s.mean() * 100),
        )
    )

    st.subheader("🏨 Head-to-Head Hotel Performance Summary")
    st.dataframe(
        hotel_comp.style.format(
            {
                "Total_Bookings": "{:,}",
                "Cancelled_Bookings": "{:,}",
                "Cancellation_Rate": "{:.2f}%",
                "Avg_ADR": "{:.2f}",
                "Avg_Lead_Time": "{:.1f} days",
                "Avg_Nights": "{:.2f}",
                "Repeat_Guest_Pct": "{:.2f}%",
            }
        ),
        use_container_width=True,
    )

    h1, h2 = st.columns(2)
    with h1:
        hotel_month = (
            df_filtered.groupby(["arrival_year_month", "arrival_year", "arrival_month_num", "hotel"], as_index=False)
            .agg(cancel_rate=("is_canceled", lambda s: s.mean() * 100))
            .sort_values(["arrival_year", "arrival_month_num"])
        )
        fig_hm = px.line(
            hotel_month,
            x="arrival_year_month",
            y="cancel_rate",
            color="hotel",
            markers=True,
            title="Monthly Cancellation Rate (%): City vs Resort Hotel",
            labels={"arrival_year_month": "Year-Month", "cancel_rate": "Cancellation Rate (%)", "hotel": "Hotel"},
        )
        fig_hm.update_xaxes(tickangle=-35)
        st.plotly_chart(style_fig(fig_hm, height=390), use_container_width=True)

    with h2:
        hotel_seg = (
            df_filtered.groupby(["market_segment", "hotel"], as_index=False)
            .agg(bookings=("booking_id", "count"))
        )
        fig_hs = px.bar(
            hotel_seg,
            x="market_segment",
            y="bookings",
            color="hotel",
            barmode="group",
            title="Bookings by Market Segment & Hotel Type",
            labels={"market_segment": "Market Segment", "bookings": "Bookings", "hotel": "Hotel"},
        )
        fig_hs.update_xaxes(tickangle=-25)
        st.plotly_chart(style_fig(fig_hs, height=390), use_container_width=True)

# --------------------------------------
# TAB 3: SEGMENTS & GEOGRAPHY
# --------------------------------------
with tab_segments:
    s1, s2 = st.columns(2)

    with s1:
        deposit_summary = (
            df_filtered.groupby("deposit_type", as_index=False)
            .agg(
                bookings=("booking_id", "count"),
                cancel_rate=("is_canceled", lambda s: s.mean() * 100),
            )
            .sort_values("bookings", ascending=False)
        )
        fig_deposit = px.bar(
            deposit_summary,
            x="deposit_type",
            y="bookings",
            color="cancel_rate",
            color_continuous_scale="Sunset",
            title="Bookings & Cancellation Rate by Deposit Type",
            labels={
                "deposit_type": "Deposit Type",
                "bookings": "Bookings",
                "cancel_rate": "Cancel Rate (%)",
            },
        )
        st.plotly_chart(style_fig(fig_deposit, height=400), use_container_width=True)

    with s2:
        segment_summary = (
            df_filtered.groupby("market_segment", as_index=False)
            .agg(
                bookings=("booking_id", "count"),
                cancel_rate=("is_canceled", lambda s: s.mean() * 100),
            )
            .sort_values("bookings", ascending=False)
        )
        fig_segment = px.bar(
            segment_summary,
            x="market_segment",
            y="bookings",
            color="cancel_rate",
            color_continuous_scale="Sunset",
            title="Bookings & Cancellation Rate by Market Segment",
            labels={
                "market_segment": "Market Segment",
                "bookings": "Bookings",
                "cancel_rate": "Cancel Rate (%)",
            },
        )
        fig_segment.update_xaxes(tickangle=-25)
        st.plotly_chart(style_fig(fig_segment, height=400), use_container_width=True)

    g1, g2, g3 = st.columns(3)

    with g1:
        country_summary = (
            df_filtered.dropna(subset=["country"])
            .groupby("country", as_index=False)
            .agg(
                bookings=("booking_id", "count"),
                cancel_rate=("is_canceled", lambda s: s.mean() * 100),
            )
            .sort_values("bookings", ascending=False)
            .head(10)
        )
        fig_country = px.bar(
            country_summary,
            x="country",
            y="bookings",
            color="cancel_rate",
            color_continuous_scale="Blues",
            title="Top 10 Countries by Bookings",
            labels={"country": "Country", "bookings": "Bookings", "cancel_rate": "Cancel Rate (%)"},
        )
        st.plotly_chart(style_fig(fig_country, height=390), use_container_width=True)

    with g2:
        channel_summary = (
            df_filtered.groupby("distribution_channel", as_index=False)
            .agg(
                bookings=("booking_id", "count"),
                cancel_rate=("is_canceled", lambda s: s.mean() * 100),
            )
            .sort_values("bookings", ascending=False)
        )
        fig_channel = px.bar(
            channel_summary,
            x="distribution_channel",
            y="cancel_rate",
            color="distribution_channel",
            title="Cancellation Rate (%) by Channel",
            labels={
                "distribution_channel": "Distribution Channel",
                "cancel_rate": "Cancellation Rate (%)",
            },
        )
        st.plotly_chart(style_fig(fig_channel, height=390), use_container_width=True)

    with g3:
        cust_summary = (
            df_filtered.groupby("customer_type", as_index=False)
            .agg(
                bookings=("booking_id", "count"),
                cancel_rate=("is_canceled", lambda s: s.mean() * 100),
            )
            .sort_values("cancel_rate", ascending=False)
        )
        fig_cust = px.bar(
            cust_summary,
            x="customer_type",
            y="cancel_rate",
            color="customer_type",
            title="Cancellation Rate (%) by Customer Type",
            labels={"customer_type": "Customer Type", "cancel_rate": "Cancellation Rate (%)"},
        )
        st.plotly_chart(style_fig(fig_cust, height=390), use_container_width=True)

# --------------------------------------
# TAB 4: REVENUE & PRICING
# --------------------------------------
with tab_revenue:
    rev1, rev2 = st.columns(2)

    with rev1:
        adr_month = (
            df_filtered.groupby(["arrival_year_month", "arrival_year", "arrival_month_num"], as_index=False)
            .agg(avg_adr=("adr", "mean"))
            .sort_values(["arrival_year", "arrival_month_num"])
        )
        fig_adr_trend = px.line(
            adr_month,
            x="arrival_year_month",
            y="avg_adr",
            markers=True,
            title="Monthly Average Daily Rate (ADR) Trend",
            labels={"arrival_year_month": "Year-Month", "avg_adr": "Average ADR"},
        )
        fig_adr_trend.update_xaxes(tickangle=-35)
        st.plotly_chart(style_fig(fig_adr_trend, height=390), use_container_width=True)

    with rev2:
        risk_mask = df_filtered["is_canceled"] == 1
        if "is_zero_night" in df_filtered.columns:
            risk_mask = risk_mask & (df_filtered["is_zero_night"] == 0)
        if "is_adr_outlier" in df_filtered.columns:
            risk_mask = risk_mask & (df_filtered["is_adr_outlier"] == 0)

        risk_by_seg = (
            df_filtered.loc[risk_mask]
            .groupby("market_segment", as_index=False)
            .agg(canceled_revenue_risk=("booking_revenue", "sum"))
            .sort_values("canceled_revenue_risk", ascending=False)
        )
        fig_risk_seg = px.bar(
            risk_by_seg,
            x="market_segment",
            y="canceled_revenue_risk",
            color="market_segment",
            title="Revenue at Risk (ADR × Nights) by Market Segment",
            labels={"market_segment": "Market Segment", "canceled_revenue_risk": "Revenue at Risk"},
        )
        fig_risk_seg.update_xaxes(tickangle=-25)
        st.plotly_chart(style_fig(fig_risk_seg, height=390), use_container_width=True)

    fig_adr_box = px.box(
        df_filtered,
        x="is_canceled",
        y="adr",
        color="is_canceled",
        title="ADR Distribution by Cancellation Status (0 = Not Canceled, 1 = Canceled)",
        labels={"is_canceled": "Is Canceled", "adr": "Average Daily Rate (ADR)"},
    )
    st.plotly_chart(style_fig(fig_adr_box, height=380), use_container_width=True)

# --------------------------------------
# TAB 5: STAY & GUEST BEHAVIOR
# --------------------------------------
with tab_behavior:
    b_m1, b_m2, b_m3 = st.columns(3)
    b_m1.metric("Average Lead Time (Days)", f"{avg_lead_time:.1f}")
    b_m2.metric("Average Total Nights", f"{avg_nights:.2f}")
    b_m3.metric("Average Guests / Booking", f"{avg_guests:.2f}")

    b1, b2 = st.columns(2)

    with b1:
        nights_capped = df_filtered[df_filtered["total_nights"] <= 14].copy()
        nights_summary = (
            nights_capped.groupby("total_nights", as_index=False)
            .agg(
                bookings=("booking_id", "count"),
                cancel_rate=("is_canceled", lambda s: s.mean() * 100),
            )
        )
        fig_nights = px.line(
            nights_summary,
            x="total_nights",
            y="cancel_rate",
            markers=True,
            title="Cancellation Rate (%) by Length of Stay (Up to 14 Nights)",
            labels={"total_nights": "Total Nights", "cancel_rate": "Cancellation Rate (%)"},
        )
        st.plotly_chart(style_fig(fig_nights, height=390), use_container_width=True)

    with b2:
        prev_cancel_summary = (
            df_filtered.assign(
                had_prev_cancel=lambda d: d["previous_cancellations"] > 0
            )
            .groupby("had_prev_cancel", as_index=False)
            .agg(
                bookings=("booking_id", "count"),
                cancel_rate=("is_canceled", lambda s: s.mean() * 100),
            )
        )
        prev_cancel_summary["Status"] = prev_cancel_summary["had_prev_cancel"].map(
            {True: "Has Previous Cancellations", False: "No Previous Cancellations"}
        )
        fig_prev = px.bar(
            prev_cancel_summary,
            x="Status",
            y="cancel_rate",
            color="Status",
            title="Impact of Previous Cancellations on Cancellation Rate (%)",
            labels={"cancel_rate": "Cancellation Rate (%)"},
        )
        st.plotly_chart(style_fig(fig_prev, height=390), use_container_width=True)

    b3, b4 = st.columns(2)

    with b3:
        req_summary = (
            df_filtered.groupby("total_of_special_requests", as_index=False)
            .agg(
                bookings=("booking_id", "count"),
                cancel_rate=("is_canceled", lambda s: s.mean() * 100),
            )
        )
        fig_req = px.bar(
            req_summary,
            x="total_of_special_requests",
            y="cancel_rate",
            title="Cancellation Rate (%) by Special Requests Count",
            labels={
                "total_of_special_requests": "Special Requests",
                "cancel_rate": "Cancellation Rate (%)",
            },
        )
        st.plotly_chart(style_fig(fig_req, height=380), use_container_width=True)

    with b4:
        changes_summary = (
            df_filtered.assign(
                has_changes=lambda d: d["booking_changes"] > 0
            )
            .groupby("has_changes", as_index=False)
            .agg(
                bookings=("booking_id", "count"),
                cancel_rate=("is_canceled", lambda s: s.mean() * 100),
            )
        )
        changes_summary["Booking Changes"] = changes_summary["has_changes"].map(
            {True: "1+ Changes Made", False: "No Changes Made"}
        )
        fig_changes = px.bar(
            changes_summary,
            x="Booking Changes",
            y="cancel_rate",
            color="Booking Changes",
            title="Cancellation Rate (%) by Booking Changes",
            labels={"cancel_rate": "Cancellation Rate (%)"},
        )
        st.plotly_chart(style_fig(fig_changes, height=380), use_container_width=True)

    b5, b6 = st.columns(2)

    with b5:
        park_summary = (
            df_filtered.assign(
                has_parking=lambda d: d["required_car_parking_spaces"] > 0
            )
            .groupby("has_parking", as_index=False)
            .agg(
                bookings=("booking_id", "count"),
                cancel_rate=("is_canceled", lambda s: s.mean() * 100),
            )
        )
        park_summary["Parking"] = park_summary["has_parking"].map(
            {True: "Parking Requested", False: "No Parking Requested"}
        )
        fig_park = px.bar(
            park_summary,
            x="Parking",
            y="cancel_rate",
            color="Parking",
            title="Cancellation Rate (%) by Parking Request",
            labels={"cancel_rate": "Cancellation Rate (%)"},
        )
        st.plotly_chart(style_fig(fig_park, height=380), use_container_width=True)

    with b6:
        wait_summary = (
            df_filtered.assign(
                was_waitlisted=lambda d: d["days_in_waiting_list"] > 0
            )
            .groupby("was_waitlisted", as_index=False)
            .agg(
                bookings=("booking_id", "count"),
                cancel_rate=("is_canceled", lambda s: s.mean() * 100),
            )
        )
        wait_summary["Waiting List"] = wait_summary["was_waitlisted"].map(
            {True: "Had Waiting List Days", False: "No Waiting List"}
        )
        fig_wait = px.bar(
            wait_summary,
            x="Waiting List",
            y="cancel_rate",
            color="Waiting List",
            title="Cancellation Rate (%) by Waiting List Status",
            labels={"cancel_rate": "Cancellation Rate (%)"},
        )
        st.plotly_chart(style_fig(fig_wait, height=380), use_container_width=True)

# --------------------------------------
# TAB 6: RISK MATRIX & WHAT-IF SIMULATOR
# --------------------------------------
with tab_risk:
    st.subheader("🧮 Interactive Cancellation Risk Estimator (Historical Lookup)")
    sim1, sim2, sim3, sim4 = st.columns(4)
    sim_hotel = sim1.selectbox("Hotel", options=hotel_options)
    sim_seg = sim2.selectbox("Market Segment", options=segment_options)
    sim_dep = sim3.selectbox("Deposit Type", options=deposit_options)
    sim_lead = sim4.selectbox("Lead Time Bucket", options=lead_bucket_options)

    sim_subset = df[
        (df["hotel"] == sim_hotel)
        & (df["market_segment"] == sim_seg)
        & (df["deposit_type"] == sim_dep)
        & (df["lead_time_bucket"] == sim_lead)
    ]

    if len(sim_subset) > 0:
        est_rate = sim_subset["is_canceled"].mean() * 100
        est_adr = sim_subset["adr"].mean()
        risk_tier = "HIGH RISK 🔴" if est_rate >= 60 else ("MEDIUM RISK 🟡" if est_rate >= 30 else "LOW RISK 🟢")
        st.info(
            f"**Estimated Cancellation Risk:** `{est_rate:.2f}%` ({risk_tier}) | "
            f"**Historical Sample:** `{len(sim_subset):,}` bookings | **Avg ADR:** `{est_adr:.2f}`"
        )
    else:
        st.info("Is exact combination ke liye dataset mein koi historical booking nahi mili.")

    st.markdown("---")
    st.subheader("🔥 High-Risk Segment Combinations (Filtered Data)")
    min_combo_bookings = st.slider(
        "Minimum bookings in combination to display",
        min_value=10,
        max_value=500,
        value=50,
        step=10,
    )

    risk_mask_base = df_filtered["is_canceled"] == 1
    if "is_zero_night" in df_filtered.columns:
        risk_mask_base = risk_mask_base & (df_filtered["is_zero_night"] == 0)
    if "is_adr_outlier" in df_filtered.columns:
        risk_mask_base = risk_mask_base & (df_filtered["is_adr_outlier"] == 0)

    combo_df = (
        df_filtered.groupby(["lead_time_bucket", "deposit_type", "market_segment"], as_index=False)
        .agg(
            bookings=("booking_id", "count"),
            cancellations=("is_canceled", "sum"),
            cancel_rate=("is_canceled", lambda s: s.mean() * 100),
            revenue_at_risk=("booking_revenue", lambda s: s[risk_mask_base.loc[s.index]].sum()),
        )
    )
    combo_df = combo_df[combo_df["bookings"] >= min_combo_bookings].sort_values(
        "cancel_rate", ascending=False
    )

    st.dataframe(
        combo_df.head(20).style.format(
            {
                "bookings": "{:,}",
                "cancellations": "{:,}",
                "cancel_rate": "{:.2f}%",
                "revenue_at_risk": "{:,.0f}",
            }
        ),
        use_container_width=True,
    )

    res_status = (
        df_filtered["reservation_status"]
        .value_counts()
        .reset_index()
    )
    res_status.columns = ["reservation_status", "bookings"]
    fig_res = px.bar(
        res_status,
        x="reservation_status",
        y="bookings",
        color="reservation_status",
        title="Reservation Status Breakdown",
    )
    st.plotly_chart(style_fig(fig_res, height=370), use_container_width=True)

# ======================================
# ALWAYS-VISIBLE DATA EXPLORER TABLE
# ======================================
st.markdown("---")
st.markdown(
    '<div class="section-banner">📋 Filtered Booking Records (Data Explorer)</div>',
    unsafe_allow_html=True,
)

search_booking_id = st.text_input(
    "🔍 Search by Booking ID (exact or partial match)",
    value="",
)
explorer_df = df_filtered.copy()
if search_booking_id.strip():
    explorer_df = explorer_df[
        explorer_df["booking_id"]
        .astype(str)
        .str.contains(search_booking_id.strip(), case=False, na=False)
    ]

all_cols = [c for c in explorer_df.columns if c not in ["arrival_date_dt", "booking_revenue"]]
default_cols = [
    c
    for c in [
        "booking_id",
        "hotel",
        "arrival_date",
        "country",
        "market_segment",
        "customer_type",
        "deposit_type",
        "lead_time",
        "lead_time_bucket",
        "total_nights",
        "total_guests",
        "adr",
        "total_of_special_requests",
        "booking_changes",
        "reservation_status",
        "is_canceled",
    ]
    if c in all_cols
]

col_sel_1, col_sel_2 = st.columns([3, 1])
with col_sel_1:
    selected_cols = st.multiselect(
        "Select columns to display",
        options=all_cols,
        default=default_cols,
    )
with col_sel_2:
    row_limit = st.slider(
        "Rows to preview",
        min_value=20,
        max_value=500,
        value=100,
        step=20,
    )

view_df = explorer_df[selected_cols if selected_cols else default_cols].head(row_limit)
st.dataframe(view_df, use_container_width=True)

csv_bytes = view_df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="⬇️ Download Filtered Preview (CSV)",
    data=csv_bytes,
    file_name="filtered_hotel_bookings.csv",
    mime="text/csv",
)

# ======================================
# FOOTER
# ======================================
st.markdown("---")
st.caption("Source: Hotel Booking Demand Dataset (Kaggle) | Built with Streamlit & Plotly")