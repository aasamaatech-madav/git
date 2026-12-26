import pandas as pd

df = pd.read_csv("superstore_orders.csv")
print(df.head())

extract=df.sort_values(['city','sales'],ascending=[True,False])

print(extract)


data = {
    'order_id': ['01', '02', '03', '04', '05', '06', '07', '08'],
    'city': ['Mumbai', 'Delhi', 'Mumbai', 'Bangalore', 'Delhi', 'Mumbai', 'Delhi', 'Bangalore'],
    'category': ['Tech', 'Furniture', 'Tech', 'Office', 'Tech', 'Furniture', 'Office', 'Tech'],
    'sales': [25000, 8000, 15000, 3000, 32000, 12000, 5500, 18000],
    'profit': [5000, -500, 3200, 800, 8000, 1200, 600, 4000],
    'status': ['completed', 'completed', 'completed', 'cancelled', 'completed', 'completed', 'cancelled', 'completed']
}

practice= pd.DataFrame(data)
print(practice)

city_sales=practice.groupby('city')['sales'].sum()
print(city_sales)

multi_group=practice.groupby(['city','category'])['sales'].sum()
print(multi_group)

summary=practice.groupby('city').agg(
    total_sales=('sales','sum'),
    avg_profit=('profit','mean'),
    order_count=('order_id','count')
    
)

print(summary)

#using transform function

practice['city_avg_sales']=practice.groupby('city')['sales'].transform('mean')
print(practice[['order_id','category','sales','city_avg_sales']])
