import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_excel("Cleaned Task1.xlsx")


print(df['Date'].dtype)
df['Date'] = pd.to_datetime(df['Date'])


# Calculating monthly revenue for each month
monthly_revenue = df.groupby(
    df['Date'].dt.to_period('M')
)['TotalPrice'].sum()

print("Monthly revenue for each month ")
print(monthly_revenue)

# Graph for monthly Revenue
monthly_revenue.index = monthly_revenue.index.astype(str)

plt.figure(figsize=(14, 5))
monthly_revenue.plot(kind='line', marker='o')

plt.title('Monthly Revenue Trend')
plt.xlabel('Month')
plt.ylabel('Revenue')
plt.xticks(rotation=45)
plt.grid()
plt.show()

# Count montly order count
monthly_orders = df.groupby(
    df['Date'].dt.to_period('M')
).size()

# Monthy Orders are:
print(monthly_orders)