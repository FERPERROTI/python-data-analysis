import pandas as pd

data = pd.read_csv("sales.csv")

total_sales = data.groupby("product")["revenue"].sum()

print(total_sales)