"""File 05: Pandas selection, filtering and sorting (Beginner)."""
import pandas as pd

df = pd.DataFrame({
    "Name": ["Asha", "Ravi", "Neha", "Kabir", "Isha", "Dev"],
    "Department": ["Sales", "IT", "HR", "IT", "Sales", "HR"],
    "Age": [22, 25, 24, 28, 21, 26],
    "Salary": [28000, 45000, 32000, 52000, 30000, 35000],
})
print("--- Original data ---")
print(df)

# Select one or more columns
print("\nNames:")
print(df["Name"])
print("\nName and Salary:")
print(df[["Name", "Salary"]])

# Select rows by position and by condition
print("\nFirst two rows:")
print(df.iloc[0:2])
print("\nEmployees in IT:")
print(df.loc[df["Department"] == "IT"])

# Combine conditions with & (AND) and | (OR)
print("\nAge >= 24 AND Salary > 30000:")
print(df[(df["Age"] >= 24) & (df["Salary"] > 30000)])

# Sort by one or more columns
print("\nSalary: highest to lowest:")
print(df.sort_values("Salary", ascending=False))
print("\nDepartment A-Z, then Salary high to low:")
print(df.sort_values(["Department", "Salary"], ascending=[True, False]))

# PRACTICE: Find employees under 25; filter Sales with salary >= 29000;
# sort employees by Age from highest to lowest.
