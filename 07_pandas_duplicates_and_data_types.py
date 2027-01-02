"""File 07: Removing duplicates and correcting data types."""
import pandas as pd

df = pd.DataFrame({
    "Customer": [" Asha ", "Ravi", "Asha", "Neha", "Ravi"],
    "Age": ["22", "25", "22", "twenty-four", "25"],
    "JoinDate": ["2026-01-10", "2026-02-12", "2026-01-10", "not-known", "2026-02-12"],
    "Amount": ["1200.50", "900", "1200.50", "750", "900"],
})
print("--- Original data ---")
print(df)
print("\nOriginal data types:")
print(df.dtypes)

# Remove extra spaces and convert text columns to suitable types
df["Customer"] = df["Customer"].str.strip()
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
df["JoinDate"] = pd.to_datetime(df["JoinDate"], errors="coerce")

print("\nData types after conversion:")
print(df.dtypes)
print("\nMissing values created by invalid entries:")
print(df.isna().sum())

# Identify and remove duplicate rows
print("\nDuplicate row flags:")
print(df.duplicated())
df_clean = df.drop_duplicates().copy()

# Keep one row per customer
unique_customers = df_clean.drop_duplicates(subset=["Customer"])
print("\n--- Cleaned records ---")
print(df_clean)
print("\nOne record per customer:")
print(unique_customers)

# PRACTICE: Try keep="last"; convert Age to nullable integer with astype("Int64");
# count unique customers with nunique().
