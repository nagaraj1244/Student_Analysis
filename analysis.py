import pandas as pd

df = pd.read_csv("student_data.csv")

print("STUDENT PERFORMANCE DATA")
print(df)

print("\nTotal Students:", len(df))

print("\nColumn Names:")
print(df.columns)

print("\nDataset Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())
import pandas as pd

df = pd.read_csv("student_data.csv")

print("ORIGINAL DATA")
print(df)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Remove rows containing missing values
df = df.dropna()

# Display cleaned data
print("\nCLEANED DATA")
print(df)

print("\nTotal Students After Cleaning:", len(df))

import pandas as pd
import numpy as np

df = pd.read_csv("student_data.csv")

df = df.drop_duplicates()
df = df.dropna()

subjects = ["Maths", "Science", "English", "Computer"]

df["Total"] = df[subjects].sum(axis=1)

df["Average"] = df[subjects].mean(axis=1)

df["Percentage"] = (df["Total"] / 400) * 100

df["Highest_Mark"] = df[subjects].max(axis=1)

df["Lowest_Mark"] = df[subjects].min(axis=1)

print("STUDENT PERFORMANCE ANALYSIS")

print(df[["Student_ID", "Name", "Total", "Average",
          "Percentage", "Highest_Mark", "Lowest_Mark"]])

print("\nClass Average:", np.mean(df["Percentage"]))

print("Highest Percentage:", np.max(df["Percentage"]))

print("Lowest Percentage:", np.min(df["Percentage"]))