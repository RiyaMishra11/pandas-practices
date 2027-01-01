"""
Pandas Learning Series - File 04
Topic: Reading and Writing CSV Files
Level: Beginner

Run:
    python 04_pandas_read_write_csv.py

This script creates its own sample CSV, reads it, and saves a new CSV.
"""
from pathlib import Path
import pandas as pd

input_file = Path("students_sample.csv")
output_file = Path("students_report.csv")

# Create sample data so this lesson runs without an external dataset.
sample_data = pd.DataFrame({
    "Student": ["Asha", "Ravi", "Neha", "Kabir", "Isha"],
    "Subject": ["Maths", "Science", "Maths", "English", "Science"],
    "Marks": [88, 76, 95, 67, 82],
})
sample_data.to_csv(input_file, index=False)
print(f"Created sample file: {input_file.resolve()}")

# Read the CSV file into a DataFrame.
df = pd.read_csv(input_file)
print("\\n--- Data read from CSV ---")
print(df)

# Basic analysis.
print("\\nAverage marks:", df["Marks"].mean())
print("\\nStudents scoring 80 or above:")
print(df.loc[df["Marks"] >= 80])

# Save selected columns and rows as a report.
report = df.loc[df["Marks"] >= 80, ["Student", "Marks"]]
report.to_csv(output_file, index=False)

print(f"\\nReport saved to: {output_file.resolve()}")
print("\\n--- Saved report preview ---")
print(pd.read_csv(output_file))

# PRACTICE:
# 1. Change the filter to Marks >= 75.
# 2. Save all columns instead of two columns.
# 3. Try df.to_excel("students_report.xlsx", index=False).
#    For Excel export, install openpyxl: pip install openpyxl
