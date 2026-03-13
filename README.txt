# Sales Data Analysis with Python

## Overview

This project demonstrates a simple sales data analysis using Python and the Pandas library.  
The script reads a CSV file containing sales data and calculates the total revenue generated for each product.

The goal of this project is to demonstrate basic data processing and aggregation techniques commonly used in data analysis.

---

## Technologies Used

- Python
- Pandas

---

## Code

```python
import pandas as pd

data = pd.read_csv("sales.csv")

total_sales = data.groupby("product")["revenue"].sum()

print(total_sales)