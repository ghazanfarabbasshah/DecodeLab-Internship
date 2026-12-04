import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_excel("Cleaned Task1.xlsx")
print(df.head())

# Histogram Chart to Show Number of Order and Total Price
plt.figure(figsize=(8, 5))

sns.histplot(df['TotalPrice'], bins=20, kde=True)

plt.title('Distribution of Total Price')
plt.xlabel('Total Price')
plt.ylabel('Number of Orders')

plt.show()

# Bar Charts for examining Payment Methods and Order Status
plt.figure(figsize=(8, 5))

sns.countplot(data=df, x='PaymentMethod')

plt.title('Orders by Payment Method')
plt.xlabel('Payment Method')
plt.ylabel('Number of Orders')
plt.xticks(rotation=45)

plt.show()