import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('day25_sales_data.csv')
df['revenue'] = df['price'] * df['quantity']

grouped = df.groupby('product')['revenue'].sum()

grouped.plot(kind='bar')
plt.xlabel('Product')
plt.ylabel('Revenue')
plt.title('Revenue by Product')
plt.show()
