import pandas as pd
import matplotlib.pyplot as plt

# Load sales data
df = pd.read_csv('sales_data.csv', parse_dates=['order_date'])
df['revenue'] = df['quantity'] * df['unit_price']

# Monthly revenue trend
monthly = df.resample('ME', on='order_date')['revenue'].sum()
monthly.plot(title='Monthly Revenue Trend')
plt.savefig('monthly_revenue.png')

# Top 10 products by revenue
top_products = df.groupby('product')['revenue'].sum().nlargest(10)
print(top_products)

# Regional performance
region = df.groupby('region')['revenue'].sum().sort_values(ascending=False)
print(region)
