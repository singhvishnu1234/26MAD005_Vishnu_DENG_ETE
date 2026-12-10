from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
books = pd.read_csv(ROOT / "books.csv")
sales = pd.read_csv(ROOT / "sales.csv")

never_sold = books.loc[~books.book_id.isin(sales.book_id), ["title"]]
print("Never-sold books:")
print(never_sold.to_string(index=False))

payment_counts = (sales.assign(payment_mode=sales.payment.fillna("Unknown"))
                  .groupby("payment_mode").size().rename("sale_count")
                  .reset_index()
                  .sort_values("sale_count", ascending=False))
print("\nSales by payment mode:")
print(payment_counts.to_string(index=False))

'''
output: 

Never-sold books:
     title
Cook Smart

Sales by payment mode:
payment_mode  sale_count
         UPI           4
        Card           3
     Unknown           2
        Cash           1

'''