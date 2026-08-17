from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
customers=pd.read_csv(ROOT/'data/customers.csv')
products=pd.read_csv(ROOT/'data/products.csv')
orders=pd.read_csv(ROOT/'data/orders.csv',parse_dates=['order_date'])
df=orders.merge(customers,on='customer_id').merge(products[['product_id','category']],on='product_id')
df['month']=df.order_date.dt.to_period('M').astype(str)
monthly=df.groupby('month',as_index=False).net_revenue.sum().rename(columns={'net_revenue':'revenue'})
regions=df.groupby('region',as_index=False).agg(revenue=('net_revenue','sum'),customers=('customer_id','nunique'),orders=('order_id','nunique')).sort_values('revenue',ascending=False)
categories=df.groupby('category',as_index=False).agg(revenue=('net_revenue','sum'),units_sold=('quantity','sum')).sort_values('revenue',ascending=False)
cv=df.groupby('customer_id',as_index=False).agg(orders=('order_id','nunique'),revenue=('net_revenue','sum'),avg_order_value=('net_revenue','mean'))
cv['customer_segment']=pd.qcut(cv.revenue,4,labels=['Low Value','Mid Value','High Value','VIP'])
out=ROOT/'outputs';out.mkdir(exist_ok=True)
monthly.to_csv(out/'monthly_revenue.csv',index=False)
regions.to_csv(out/'region_performance.csv',index=False)
categories.to_csv(out/'category_performance.csv',index=False)
cv.to_csv(out/'customer_value_segments.csv',index=False)
print('Pipeline completed.')
