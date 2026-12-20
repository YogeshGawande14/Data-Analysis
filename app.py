import pandas as pd

# Read the CSV file into a DataFrame
df = pd.read_csv("stud_data.csv")

# Print the first 5 rows (pass a number like 10 to see more)
print("First 5 rows:")
print(df.head())

# Print the last 5 rows
print("\nLast 5 rows:")
print(df.tail())

# Print the number of rows and columns as (rows, columns)
print("\nDataset shape:")
print(df.shape)

# Print column names, non-null counts, and data types
print("\nDataset info:")
df.info()

# Print summary statistics for the total_marks column
print("\nSummary statistics for total_marks:")
print(df["total_marks"].describe())