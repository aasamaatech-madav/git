import numpy as np

import pandas as pd

df=pd.read_csv("https://raw.githubusercontent.com/dsrscientist/dataset1/master/titanic_train.csv")

print(df.isnull().sum())

print((df.isnull().mean()*100).round(2))

print(df.duplicated().sum())


#checking the distribution of categorical data

print(df["Embarked"].value_counts())

print(df['Embarked'].mode())

mode_embarked=df['Embarked'].mode()[0]

df['Embarked']=df['Embarked'].fillna(mode_embarked)

print(df.isnull().sum())


#checking the age

median_age=df['Age'].median()

df['Age']=df['Age'].fillna(median_age)

print(df.isnull().sum())


#new dataset

dup_df=pd.DataFrame([
    
    (1,"Apple",100,"2024-01-01"),
    (1,"Apple",100,"2024-01-01"),
    
    (2,"Banana",50,"2024-01-01 10.00"),
    (3,"Banana",50,"2024-01-01 10.05"),
    
    (3,"Orange",30,"2024-01-02"),
    (4,"Orange",30,"2024-01-02"),
    
    

],columns=["order_id","item","Price","Time_stamp"])

print(dup_df)

dup_df=dup_df.drop_duplicates()

print(dup_df)

first_orders=dup_df.sort_values("Time_stamp",ascending=True).drop_duplicates(subset=["order_id"],keep="last")

print(dup_df)

print(first_orders)

rrr=dup_df.sort_values("Time_stamp",ascending=True).drop_duplicates(subset=['item'],keep="last")

print(rrr)


dup_df["item"]=dup_df["item"].str.lower().str.strip()

print(dup_df)


#Data Types and convesrsion

import pandas as pd

raw_df = pd.DataFrame({
    'order_id': ['101', '102', '103', '104'],
    'price': ['$1,200.50', '$850.00', 'Free', '$420.75'],
    'quantity': ['2', '5', '1', '3'],
    'order_date': ['2024-01-05', '2024/01/12', 'invalid_date', '2024-02-01'],
    'status': ['Delivered', 'Pending', 'Delivered', 'Cancelled']
})

print("Before cleaning:\n", raw_df.dtypes)


raw_df['quantity']=raw_df['quantity'].astype(int)

print(raw_df.dtypes)

raw_df['order_date']=pd.to_datetime(raw_df['order_date'],errors='coerce')

print(raw_df.dtypes)

raw_df['status'] = raw_df['status'].astype('category')

print(raw_df.dtypes)


data = {
    "Order_ID": ["ORD-101", "ORD-102", "ORD-103", "ORD-104", "ORD-102", "ORD-105"],
    "Order_Date": ["2026-01-15", "2026-02-20", "invalid_date", "2026-03-10", "2026-02-20", "2026-03-25"],
    "City": ["Madurai", "Chennai", "Madurai", "Coimbatore", "Chennai", "Salem"],
    "Product": ["Laptop", "Mouse", "Monitor", "Keyboard", "Mouse", "Headphones"],
    "Sales": ["$1,200.50", "$25.00", "N/A", "$85.50", "$25.00", "$150.00"],
    "Quantity": [1, 2, 1, None, 2, 3]
}

dataset=pd.DataFrame(data);

print("\n the original messy data: \n")

print(dataset)


print("Duplicated rows found :")

print(dataset.duplicated().sum())

dataset=dataset.drop_duplicates()
print(dataset)

dataset["Sales"]=(
    dataset["Sales"]
    .str.replace("$","",regex=False)
    .str.replace(",","",regex=False)
    
      
)

#pd.to_numeric converts even the invalid to Nan,,,but astype(int) creashes
dataset["Sales"]=pd.to_numeric(dataset["Sales"],errors="coerce")


print(dataset)


#df.info()  or df.dtypes
print(dataset.info())


dataset["Order_Date"]=pd.to_datetime(dataset["Order_Date"],errors="coerce")

print(dataset.info())


dataset["Month_name"]=dataset["Order_Date"].dt.month_name()


print(dataset)

print(dataset.isna().sum())

print((dataset.isna().sum()/len(dataset))*100)

temp_df=dataset.copy()

drop_any=dataset.dropna()

print(drop_any)


print("--------ORIGINAL DATASET\n")

print("\n");

print(temp_df)

print("Dropped dataset\n")

print(drop_any)

print("Dropping specific column Sales")

print("\n")

drop_specific=dataset.dropna(subset=["Sales"])

print(drop_specific)

drop_col=dataset.dropna(axis=1)
print(drop_col)

#Filling the mixed values


#imputation

print(dataset)


dataset["Quantity"]=dataset["Quantity"].fillna(1)
print(dataset)

median_sales=dataset["Sales"].median();

dataset["Sales"]=dataset["Sales"].fillna(median_sales)

print(dataset)

dataset["Order_Date"]=dataset["Order_Date"].ffill()

print(dataset)

madurai_high=dataset[(dataset["City"]== "Madurai") & (dataset["Sales"] > 100)]

print(madurai_high)


print(temp_df)



#using isin()  function

cities=['Madurai',"Coimbatore"]
filtered_df=dataset[dataset['City'].isin(cities)]
print(filtered_df)

print(dataset["Product"]=="Mouse")
print(~(dataset["Product"]=="Mouse"))
