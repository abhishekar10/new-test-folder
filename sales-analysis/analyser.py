import pandas as pd

df = pd.read_csv('data/sample_sales.csv')

#adding a new column revenue which is the product of units sold and price of unit
df['revenue'] = df['units_sold']*df['price']


#finfing total revenue by adding all the revenue in the dataframe
totalRevenue = df['revenue'].sum()
print(f"Total Revenue: {totalRevenue}")

#finding total units sold by adding all the units in the df
totalUnitsSold = df['units_sold'].sum()
print(f"Total Units Sold : {totalUnitsSold}")

#finding total revenue per product
revenuePerProduct = df.groupby('product')['revenue'].sum()
print(f"Revenue per product : {revenuePerProduct}")
print(f"Product with highest revenue : {revenuePerProduct.idxmax()}")

#finding total revenue by region
revenuePerRegion = df.groupby('region')['revenue'].sum()
print(f"Revenue by region: {revenuePerRegion}")
unitsPerRegion = df.groupby('region')['units_sold'].sum()
print(f"Region with the highest units sold: {unitsPerRegion.idxmax()}")

#bonus stuff
#converting the date string to datetime
df['date'] = pd.to_datetime(df['date'])
df['month'] = df['date'].dt.month
revenuePerMonth = df.groupby('month')['revenue'].sum()
print(f"Revenue per month : {revenuePerMonth}")