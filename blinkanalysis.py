import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sn


#DATA ANALYSIS PYTON PROJECT - BLINKIT ANALYSIS

# Importing Raw Data 
data = pd.read_csv("blinkit_data.csv")
# print(data.head(10))


# Now explore data
print("Size of the Data",data.shape)  #gives total no of rows and column(rows,col)

# Total columns with name
print(data.columns)

# All datatypes
print(data.dtypes)   #All column with their data types name

# Now Data Cleaning


# Now let's change the different varialbe name for fat content value to unique one
# Let's see for unique value
print(data["Item Fat Content"].unique()) # It will print all the unique values in column


# def uniques(value):
#     if (value == "LF") or (value =="low fat") or (value=="Low Fat"):
#         return "Low Fat"
#     else:
#         return "Regular"

# data["Item Fat Content"] = data["Item Fat Content"].apply(uniques)

# Also we can use replace method to remove duplicate values
data["Item Fat Content"] = data["Item Fat Content"].replace({
    'LF':"Low Fat",
    'low fat':"Low Fat",
    'reg':"Regular"
})

# print(data["Item Fat Content"].head(10))
print(data["Item Fat Content"].unique()) # It will print all the unique values in column


#  Total sales, mean sales,sum of sales,  sum of sales and Average rating 
Mean_sales = (data["Sales"]).mean()
Sum_Sales = data["Sales"].sum()
Total_Sales = data["Sales"].count()
average_rating = data["Rating"].mean()
# Average sales
print(f'Total Sales: ${Mean_sales:,.0f}')
#Sum Sales
print(f'Total Sales: ${Sum_Sales:,.0f}')
#Total Sales
print(f'Total count of Sales: ${Total_Sales:,.0f}')


# Total sales by fat content chart pie .0f, .1f
# Lets analyze the fat content i.e Regular and Lower Fat
pies = data.groupby("Item Fat Content")["Sales"].count()
plt.pie(pies.values,labels=pies.index, autopct="%.1f")
plt.title("Total Sales By Fat Content")
plt.show()

# Total sales by item types  .sort_values(ascending=false)
Item = data.groupby("Item Type")["Sales"].sum().sort_values(ascending=False)
plt.figure(figsize=(10,6))
bars = plt.bar(Item.index,Item.values)
plt.xlabel("Item Name")
plt.ylabel("Total Sales")

for bar in bars:
    plt.text(bar.get_x()+ bar.get_width()/2, bar.get_height(),f'{bar.get_height():,.0f}',ha='center',va='bottom',fontsize=8)
plt.xticks(rotation=-90)
plt.show()
# plt.xticks(rotation =90)



# Fat Content By outlet for total sales

Grouped = data.groupby(["Outlet Identifier","Item Fat Content"])["Sales"].sum().unstack()
Grouped = Grouped[['Regular','Low Fat']]
ax = Grouped.plot(kind='bar',figsize=(8,5))
plt.title("Outlet Tier By Total Fat Content")
plt.xlabel("Outlet Identifier")
plt.legend(title="Item Fat Content")
plt.ylabel("Total Sales by a Outlet")
plt.show()




# Total Sales By Item Establishment Year
result = data.groupby("Outlet Establishment Year")["Sales"].sum().sort_index()
plt.figure(figsize=((9,5)))
plt.plot(result.index,result.values,marker='o',linestyle='--')
for x,y in zip(result.index,result.values):
    plt.text(x,y,f'{y:,.0f}',ha='center',va='bottom',fontsize=8)
plt.title("Total Sales By Item Establishment Year")
plt.xlabel("Outlet Establishment Year")
plt.ylabel("Sales")
plt.show()



# Total Sales By Outlet Size
size = data.groupby("Outlet Size")["Sales"].sum()
plt.figure(figsize=(6,6))
plt.pie(size.values,labels=size.index,autopct="%.1f")
plt.title("Total Sales By Outlet Size")
plt.show()


# Total Sales By Outlet Location
Groups = data.groupby(["Outlet Location Type"]).agg({"Sales":"sum"}).sort_values('Sales',ascending=False)
plt.figure(figsize=(6,6))
sn.barplot(data=Groups,y="Outlet Location Type",x="Sales")
plt.title("Total Sales By Outlet Location")
plt.show()