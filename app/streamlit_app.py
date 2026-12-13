import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Hotel Booking Analysis", layout="wide")

st.title("🏨 Hotel Booking and Cancellation Analysis")

df = pd.read_csv("data/processed/hotel_bookings_clean.csv")

st.sidebar.header("Filters")

hotel = st.sidebar.multiselect(
    "Hotel",
    options=df["hotel"].unique(),
    default=df["hotel"].unique()
)

df_filtered = df[df["hotel"].isin(hotel)]

total_bookings = len(df_filtered)
cancel_rate = df_filtered["is_canceled"].mean() * 100
avg_adr = df_filtered["adr"].mean()

col1, col2, col3 = st.columns(3)

col1.metric("Total Bookings", f"{total_bookings:,}")
col2.metric("Cancellation Rate", f"{cancel_rate:.2f}%")
col3.metric("Average ADR", f"{avg_adr:.2f}")

st.subheader("Bookings by Hotel")

hotel_counts = df_filtered["hotel"].value_counts()

fig, ax = plt.subplots()
hotel_counts.plot(kind="bar", ax=ax)
plt.xticks(rotation=0)

st.pyplot(fig)

st.subheader("Deposit Type Distribution")

deposit_counts = df_filtered["deposit_type"].value_counts()

fig2, ax2 = plt.subplots()
deposit_counts.plot(kind="bar", ax=ax2)

st.pyplot(fig2)

st.caption("Source: Hotel Booking Demand Dataset (Kaggle)")