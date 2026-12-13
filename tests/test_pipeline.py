import pandas as pd

print("Running Project Validation Tests...\n")

df = pd.read_csv("data/processed/hotel_bookings_clean.csv")

# Test 1
duplicates = df.duplicated().sum()

if duplicates == 0:
    print("PASS - No duplicate records")
else:
    print(f"FAIL - {duplicates} duplicate records found")

# Test 2
missing_country = df["country"].isnull().sum()

if missing_country == 0:
    print("PASS - No missing country values")
else:
    print(f"FAIL - {missing_country} missing country values")

# Test 3
negative_adr = (df["adr"] < 0).sum()

if negative_adr == 0:
    print("PASS - No negative ADR values")
else:
    print(f"FAIL - {negative_adr} negative ADR values")

# Test 4
invalid_guests = (
    (df["adults"] + df["children"] + df["babies"]) <= 0
).sum()

if invalid_guests == 0:
    print("PASS - No invalid guest records")
else:
    print(f"FAIL - {invalid_guests} invalid guest records")

# Test 5

if len(df) > 0:
    print("PASS - Dataset loaded successfully")
else:
    print("FAIL - Dataset is empty")