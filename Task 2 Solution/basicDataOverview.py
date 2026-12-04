import pandas as pd
df=pd.read_excel("Cleaned Task1.xlsx")

# Checking number of Rows and number of columns
print("Rows and Columns are",df.shape)

# Checking Column Names
print("\n Names of Columns:",df.columns.tolist())

# Checking Columns with Their datatypes
print(df.info())

# Checking null values in each column
print(df.isnull().sum())

# Checking duplicate Records
print("duplicate records",df.duplicated().sum())

# CHecking first and last 10 Records
print(df.head(10))
print(df.tail(10))
