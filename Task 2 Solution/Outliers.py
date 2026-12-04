import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_excel("Cleaned Task1.xlsx")

# Finding Outliers y IQR Formula 

# Calculate Q1 and Q3
Q1 = df['TotalPrice'].quantile(0.25)
Q3 = df['TotalPrice'].quantile(0.75)

# Calculate IQR
IQR = Q3 - Q1

# Calculate boundaries
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

# Identify outliers in Total Price
outliers = df[
    (df['TotalPrice'] < lower_bound) |
    (df['TotalPrice'] > upper_bound)
]

# Display results
print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower Bound:", lower_bound)
print("Upper Bound:", upper_bound)
print("Number of Outliers:", len(outliers))


# Chart for Visualizing Outliers
plt.figure(figsize=(8, 4))

sns.boxplot(x=df['TotalPrice'])

plt.title('Outlier Detection in TotalPrice')
plt.xlabel('Total Price')

plt.show()

#  Outliers in other Columns
for col in ['Quantity', 'UnitPrice', 'ItemsInCart']:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[(df[col] < lower) | (df[col] > upper)]

    print(f"{col}: {len(outliers)} outliers")

# Outlier Analysis:
# Using the IQR method, 8 potential outliers were identified
# in the TotalPrice column. All 8 values are above the upper
# bound of 3330.41. No lower outliers were detected.

# These may represent unusually high-value orders. They should
# not be removed without further investigation. 
# There is No Outliers detected in other numerical columns