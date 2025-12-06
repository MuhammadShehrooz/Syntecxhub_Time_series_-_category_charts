import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_excel("superstore_sales.xlsx")
df.to_csv("superstore_sale.csv", index = False)
print(df.head())

print(df.shape)

print(df.columns)

print(df.info())

print(df.isnull().sum())

print(df.describe())

print(df["order_date"].max())

print(df["order_date"].min())

df["month_year"] = df["order_date"].apply(lambda x: x.strftime("%Y-%m"))
print(df["month_year"])

df_trend = df.groupby("month_year").sum(numeric_only=True)["sales"].reset_index()
print(df_trend)

plt.figure(figsize = (15,5))
plt.plot(df_trend["month_year"], df_trend["sales"])
plt.xticks(rotation = "vertical", size = 8)
plt.show()

print( df[["sales", "product_name"]].sort_values("sales", ascending = False).reset_index(drop = True).iloc[:10])

top_10_sale = pd.DataFrame(df.groupby("product_name").sum(numeric_only = True)["sales"]).sort_values("sales", ascending = False).reset_index().iloc[:10]
print(top_10_sale)

most_selling_products = pd.DataFrame(df.groupby("product_name").sum(numeric_only = True)["quantity"]).sort_values("quantity", ascending = False).reset_index().iloc[:10]
print(most_selling_products)

most_preffered_ship_mode_method_1 = df.groupby("ship_mode").size().sort_values(ascending = False).reset_index(name = "Count")
print(most_preffered_ship_mode_method_1)

most_preffered_ship_mode_method_2 = df.groupby("ship_mode")["ship_mode"].count().sort_values(ascending = False).reset_index(name = "Count")
print(most_preffered_ship_mode_method_2)

plt.figure(figsize = (10, 5))
sns.countplot(x = df["ship_mode"], palette = "rainbow")
plt.show()

profitable_category_subcategory = pd.DataFrame(df.groupby(["category", "sub_category"]).sum(numeric_only = True)["profit"]).sort_values("profit", ascending = False)
print(profitable_category_subcategory)