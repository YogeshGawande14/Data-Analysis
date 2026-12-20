import pandas as pd

# Read the CSV into a DataFrame
df = pd.read_csv("collge.csv")
# head() is usefule for prinititng first 5 rows
print(df.head())
print(df[["student_name","section","semester","roll_no"]].head())
# Save the DataFrame as an Excel file

print(df.shape)
print(df.dtypes)

