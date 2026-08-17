from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
o=pd.read_csv(ROOT/'data/orders.csv',parse_dates=['order_date']);c=pd.read_csv(ROOT/'data/customers.csv');p=pd.read_csv(ROOT/'data/products.csv')
df=o.merge(c,on='customer_id').merge(p,on='product_id')
print('Revenue:',round(df.net_revenue.sum(),2));print('Orders:',df.order_id.nunique());print('Customers:',df.customer_id.nunique());print('AOV:',round(df.groupby('order_id').net_revenue.sum().mean(),2))
m=df.assign(month=df.order_date.dt.to_period('M').astype(str)).groupby('month').net_revenue.sum()
m.plot(figsize=(10,5),title='Monthly Revenue');plt.tight_layout();plt.savefig(ROOT/'dashboard/monthly_revenue.png',dpi=160);plt.close()
r=df.groupby('region').net_revenue.sum().sort_values(ascending=False)
r.plot(kind='bar',figsize=(8,5),title='Revenue by Region');plt.tight_layout();plt.savefig(ROOT/'dashboard/revenue_by_region.png',dpi=160);plt.close()
