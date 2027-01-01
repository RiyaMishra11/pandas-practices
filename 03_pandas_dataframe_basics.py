"""
Pandas Learning Series - File 03
Topic: DataFrame Basics
Level: Beginner

Run:
    python 03_pandas_dataframe_basics.py
"""
import pandas as pd

data = {
    "Employee": ["Aman", "Priya", "Rohan", "Sara", "Dev"],
    "Department": ["Sales", "IT", "HR", "IT", "Sales"],
    "Experience": [2, 4, 1, 3, 5],
    "Salary": [25000, 42000, 22000, 38000, 50000],
}

df = pd.DataFrame(data)

print("--- Complete DataFrame ---")
print(df)

# Inspect the table.
print("\\nFirst 3 rows:")
print(df.head(3))
print("\\nLast 2 rows:")
print(df.tail(2))
print("\\nShape:", df.shape)
print("\\nColumn names:", df.columns.tolist())
print("\\nData types:")
print(df.dtypes)
print("\\nDataFrame information:")
df.info()

# Select one or multiple columns.
print("\\nEmployee names:")
print(df["Employee"])
print("\\nEmployee and Salary columns:")
print(df[["Employee", "Salary"]])

# Select rows by position.
print("\\nFirst row:")
print(df.iloc[0])

# Select rows by condition.
print("\\nEmployees with salary above 30000:")
print(df.loc[df["Salary"] > 30000])

# PRACTICE:
# 1. Display only the IT department.
# 2. Select Employee and Experience columns.
# 3. Display employees with 3 or more years of experience.
