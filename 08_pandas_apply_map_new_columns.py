"""File 08: Creating columns, apply() and map() (Intermediate)."""
import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Employee": ["Asha", "Ravi", "Neha", "Kabir", "Isha"],
    "Department": ["Sales", "IT", "HR", "IT", "Sales"],
    "Salary": [28000, 45000, 32000, 52000, 30000],
})
print("--- Original data ---")
print(df)

# 1. Create a calculated column using vectorized operations
df["AnnualSalary"] = df["Salary"] * 12

# 2. Create a conditional category with numpy.select
conditions = [df["Salary"] >= 45000, df["Salary"] >= 32000]
choices = ["High", "Medium"]
df["SalaryBand"] = np.select(conditions, choices, default="Entry")

# 3. Use map() to replace category values
department_names = {
    "IT": "Information Technology",
    "HR": "Human Resources",
    "Sales": "Sales Team",
}
df["DepartmentFull"] = df["Department"].map(department_names)

# 4. Use apply() to run a function on each value
def salary_after_bonus(salary):
    return salary * 1.10

df["SalaryWith10PercentBonus"] = df["Salary"].apply(salary_after_bonus)

print("\n--- Data with new columns ---")
print(df)

# 5. Use lambda for a short transformation
df["MonthlySalaryRounded"] = df["Salary"].apply(lambda value: round(value, -2))
print("\nRounded monthly salary:")
print(df[["Employee", "Salary", "MonthlySalaryRounded"]])

# PRACTICE: Add TaxEstimate = 5% of Salary; create an Experienced label
# for AnnualSalary >= 500000; map department codes to your own descriptions.
