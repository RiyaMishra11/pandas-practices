"""
Pandas Learning Series - File 02
Topic: Series Basics
Level: Beginner

Run:
    python 02_pandas_series_basics.py
"""
import pandas as pd

# A Series is a one-dimensional labelled collection of values.
marks = pd.Series([85, 78, 92, 69, 88])
print("--- Series with default index ---")
print(marks)

# Create a Series with custom labels.
student_marks = pd.Series(
    [85, 78, 92, 69],
    index=["Asha", "Ravi", "Neha", "Kabir"]
)

print("\\n--- Series with student names ---")
print(student_marks)

# Access values by label and position.
print("\\nNeha's marks:", student_marks.loc["Neha"])
print("First student's marks:", student_marks.iloc[0])

# Useful Series operations.
print("\\nTotal marks:", student_marks.sum())
print("Average marks:", student_marks.mean())
print("Highest marks:", student_marks.max())
print("Lowest marks:", student_marks.min())

# Filter values.
print("\\nStudents scoring at least 80:")
print(student_marks[student_marks >= 80])

# PRACTICE:
# 1. Add a fifth student and their marks.
# 2. Find the median using median().
# 3. Display marks below 80.
