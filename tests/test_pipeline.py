from pathlib import Path
import pandas as pd

DATA_PATH = Path("data/processed/hotel_bookings_clean.csv")
OUT_CSV = Path("outputs/test_results.csv")
ORACLE_RECON_PATH = Path("outputs/oracle_monthly_cancellation.csv")

EXPECTED_COLUMNS = [
    "booking_id",
    "hotel",
    "is_canceled",
    "lead_time",
    "lead_time_bucket",
    "arrival_date",
    "arrival_year",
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


def add_result(
    results: list[dict],
    test_id: str,
    test_name: str,
    status: str,
    details: str,
) -> None:
    results.append(
        {
            "Test_ID": test_id,
            "Test_Name": test_name,
            "Result": status,
            "Details": details,
        }
    )


def main() -> None:
    results: list[dict] = []

    # T01: Dataset exists and loads non-empty
    if not DATA_PATH.exists():
        add_result(results, "T01", "Dataset loaded successfully", "FAIL", f"File not found: {DATA_PATH}")
        OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
        pd.DataFrame(results).to_csv(OUT_CSV, index=False)
        raise SystemExit(1)

    df = pd.read_csv(DATA_PATH)
    add_result(
        results,
        "T01",
        "Dataset loaded successfully",
        "PASS" if len(df) > 0 else "FAIL",
        f"Loaded {len(df):,} rows and {len(df.columns)} columns",
    )

    # T02: Required columns and numeric types check
    missing_cols = [c for c in EXPECTED_COLUMNS if c not in df.columns]
    numeric_cols = [
        "is_canceled",
        "lead_time",
        "total_nights",
        "total_guests",
        "adr",
        "is_zero_night",
        "is_adr_outlier",
    ]
    non_numeric = [
        c for c in numeric_cols if c in df.columns and not pd.api.types.is_numeric_dtype(df[c])
    ]
    add_result(
        results,
        "T02",
        "Required columns and data types valid",
        "PASS" if (len(missing_cols) == 0 and len(non_numeric) == 0) else "FAIL",
        "All required columns and numeric types valid"
        if not missing_cols and not non_numeric
        else f"Missing: {missing_cols}, Non-numeric: {non_numeric}",
    )

    if missing_cols:
        OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
        pd.DataFrame(results).to_csv(OUT_CSV, index=False)
        raise SystemExit(1)

    # T03: No exact duplicate records
    dup_count = int(df.duplicated().sum())
    add_result(
        results,
        "T03",
        "No duplicate records",
        "PASS" if dup_count == 0 else "FAIL",
        f"Exact duplicate rows found: {dup_count}",
    )

    # T04: Unique and non-null booking_id
    null_ids = int(df["booking_id"].isna().sum())
    unique_ids = int(df["booking_id"].nunique(dropna=True))
    add_result(
        results,
        "T04",
        "Unique non-null booking IDs",
        "PASS" if (null_ids == 0 and unique_ids == len(df)) else "FAIL",
        f"Unique IDs: {unique_ids:,} / {len(df):,}, Null IDs: {null_ids}",
    )

    # T05: Valid cancellation flag (0 or 1)
    invalid_cancel = int((~df["is_canceled"].isin([0, 1])).sum())
    add_result(
        results,
        "T05",
        "Valid cancellation values (0 or 1)",
        "PASS" if invalid_cancel == 0 else "FAIL",
        f"Invalid is_canceled rows: {invalid_cancel}",
    )

    # T06: Valid arrival_date and non-negative lead_time
    parsed_dates = pd.to_datetime(df["arrival_date"], errors="coerce")
    bad_dates = int(parsed_dates.isna().sum())
    neg_lead = int((df["lead_time"] < 0).sum())
    add_result(
        results,
        "T06",
        "Valid arrival dates and non-negative lead time",
        "PASS" if (bad_dates == 0 and neg_lead == 0) else "FAIL",
        f"Invalid dates: {bad_dates}, Negative lead_time: {neg_lead}",
    )

    # T07: Consistency of total_guests, total_nights, and missing country
    guest_sum = df["adults"].fillna(0) + df["children"].fillna(0) + df["babies"].fillna(0)
    guest_mismatch = int((df["total_guests"] != guest_sum).sum())
    invalid_guests = int((df["total_guests"] <= 0).sum())
    zero_night_mismatch = int(
        ((df["total_nights"] == 0).astype(int) != df["is_zero_night"]).sum()
    )
    missing_country = int(df["country"].isna().sum())
    add_result(
        results,
        "T07",
        "Guest, night, and country data consistency",
        "PASS"
        if (
            guest_mismatch == 0
            and invalid_guests == 0
            and zero_night_mismatch == 0
            and missing_country == 0
        )
        else "FAIL",
        f"Guest mismatches: {guest_mismatch}, Zero-guest rows: {invalid_guests}, "
        f"Zero-night flag mismatches: {zero_night_mismatch}, Missing country: {missing_country}",
    )

    # T08: Non-negative ADR and Revenue at Risk calculation
    neg_adr = int((df["adr"] < 0).sum())
    rev_mask = (
        (df["is_canceled"] == 1)
        & (df["is_zero_night"] == 0)
        & (df["is_adr_outlier"] == 0)
    )
    revenue_at_risk = float(
        (df.loc[rev_mask, "adr"] * df.loc[rev_mask, "total_nights"]).sum()
    )
    add_result(
        results,
        "T08",
        "Non-negative ADR and Revenue at Risk calculation",
        "PASS" if (neg_adr == 0 and revenue_at_risk > 0) else "FAIL",
        f"Negative ADR rows: {neg_adr}, Revenue at Risk (ADR x Nights): {revenue_at_risk:,.2f}",
    )

    # T09: Dimension values non-null integrity
    dim_cols = ["hotel", "market_segment", "distribution_channel", "customer_type", "deposit_type"]
    null_dims = {c: int(df[c].isna().sum()) for c in dim_cols if df[c].isna().sum() > 0}
    add_result(
        results,
        "T09",
        "Dimension attributes non-null integrity",
        "PASS" if len(null_dims) == 0 else "FAIL",
        "All dimension columns populated" if not null_dims else f"Null counts: {null_dims}",
    )

    # T10: Python vs Oracle monthly reconciliation
    if ORACLE_RECON_PATH.exists():
        ora_df = pd.read_csv(ORACLE_RECON_PATH)
        ora_df.columns = [c.strip().lower() for c in ora_df.columns]
        ora_df = ora_df.rename(columns={"year_month": "arrival_year_month"})

        py_mon = (
            df.groupby("arrival_year_month", as_index=False)
            .agg(
                py_bookings=("booking_id", "count"),
                py_cancelled=("is_canceled", "sum"),
            )
        )
        py_mon["py_cancel_rate"] = (py_mon["py_cancelled"] / py_mon["py_bookings"]) * 100

        merged = py_mon.merge(ora_df, on="arrival_year_month", how="outer", indicator=True)
        missing_months = int((merged["_merge"] != "both").sum())

        ora_bookings = pd.to_numeric(merged["total_bookings"], errors="coerce")
        ora_cancelled = pd.to_numeric(merged["cancelled_bookings"], errors="coerce")
        ora_rate = (ora_cancelled / ora_bookings) * 100

        bookings_ok = bool((merged["py_bookings"] == ora_bookings).all())
        cancelled_ok = bool((merged["py_cancelled"] == ora_cancelled).all())
        rate_ok = bool(((merged["py_cancel_rate"] - ora_rate).abs() <= 0.01).all())

        recon_ok = missing_months == 0 and bookings_ok and cancelled_ok and rate_ok
        add_result(
            results,
            "T10",
            "Python vs Oracle monthly reconciliation",
            "PASS" if recon_ok else "FAIL",
            f"Months: {len(merged)}, Missing matches: {missing_months}, "
            f"Bookings match: {bookings_ok}, Cancelled match: {cancelled_ok}, Rate match: {rate_ok}",
        )
    else:
        add_result(
            results,
            "T10",
            "Python vs Oracle monthly reconciliation",
            "SKIPPED",
            f"Skipped — {ORACLE_RECON_PATH} not generated yet (pending live Oracle execution)",
        )

    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    out_df = pd.DataFrame(results)
    out_df.to_csv(OUT_CSV, index=False)

    for _, row in out_df.iterrows():
        print(f"[{row['Result']}] {row['Test_ID']} - {row['Test_Name']}: {row['Details']}")
    print(f"\nClean test results saved to: {OUT_CSV}")

    if (out_df["Result"] == "FAIL").any():
        raise SystemExit(1)


if __name__ == "__main__":
    main()