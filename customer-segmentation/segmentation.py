import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# RFM features
df = pd.read_csv('transactions.csv', parse_dates=['order_date'])
snapshot = df['order_date'].max()
rfm = df.groupby('customer_id').agg(
    recency=('order_date', lambda x: (snapshot - x.max()).days),
    frequency=('order_id', 'nunique'),
    monetary=('amount', 'sum')
).reset_index()

# Clustering
X = StandardScaler().fit_transform(rfm[['recency','frequency','monetary']])
rfm['segment'] = KMeans(n_clusters=4, random_state=42, n_init=10).fit_predict(X)
print(rfm.groupby('segment').mean(numeric_only=True))
