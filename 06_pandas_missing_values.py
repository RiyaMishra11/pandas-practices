"""File 06: Handling missing values (Beginner to Intermediate)."""
import pandas as pd

df = pd.DataFrame({
    "Name": ["Asha", "Ravi", "Neha", "Kabir", "Isha"],
    "Age": [22, None, 24, 28, None],
    "City": ["Delhi", "Jaipur", None, "Pune", "Mumbai"],
    "Salary": [28000, 45000, None, 52000, 30000],
})
print("--- Original data ---")
print(df)

# Identify missing values
print("\nMissing-value mask:")
print(df.isna())
print("\nMissing values per column:")
print(df.isna().sum())

# Fill numeric gaps with median and text gaps with a label
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Salary"] = df["Salary"].fillna(df["Salary"].median())
df["City"] = df["City"].fillna("Not provided")

print("\n--- After filling missing values ---")
print(df)
print("\nMissing values remaining:")
print(df.isna().sum())

# Demonstrate dropna() on a separate small DataFrame
example = pd.DataFrame({"Name": ["Asha", "Ravi", "Neha"], "Marks": [88, None, 91]})
print("\nRows before dropna:", len(example))
print("Rows after dropna:", len(example.dropna()))

# PRACTICE: Try fillna(0) on a copy; use dropna(subset=["City"]);
# compare mean() and median() for Salary.
