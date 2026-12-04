import pandas as pd
df=pd.read_excel("Cleaned Task1.xlsx")

# Columns that have numeric datatypes
print("Numeric Datatypes Columns:-")
print(df.select_dtypes(include='number').columns)

# Statistical Summary 
print("Statistical Summary:-")
print(df[['Quantity', 'UnitPrice', 'ItemsInCart', 'TotalPrice']].describe())

# Calculate Mean and Mediam
print("Average of Total Price is ",df["TotalPrice"].mean())
print("Median of Total Price is ",df["TotalPrice"].median())