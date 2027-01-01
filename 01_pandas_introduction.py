"""
Pandas Learning Series - File 01
Topic: Introduction to Pandas
Level: Beginner

Install:
    pip install pandas

Run:
    python 01_pandas_introduction.py
"""
import pandas as pd

print("Pandas version:", pd.__version__)

# Pandas is a Python library used to work with tabular data.
# A DataFrame is like a spreadsheet table.
students = pd.DataFrame({
    "Name": ["Asha", "Ravi", "Neha", "Kabir"],
    "Age": [20, 21, 19, 22],
    "Marks": [85, 78, 92, 69],
})

print("\\nStudent table:")
print(students)

print("\\nNumber of rows and columns:", students.shape)
print("\\nColumn names:", students.columns.tolist())
print("\\nFirst two rows:")
print(students.head(2))

# PRACTICE:
# 1. Add two more students.
# 2. Add a Course column.
# 3. Print the last two rows using tail(2).
