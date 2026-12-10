from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
books = pd.read_csv(ROOT / "books.csv")
sales = pd.read_csv(ROOT / "sales.csv")

revenue = (sales.merge(books, on="book_id")
           .assign(revenue=lambda data: data.qty * data.price)
           .groupby("genre", as_index=False)["revenue"].sum()
           .rename(columns={"revenue": "total_revenue"})
           .query("total_revenue > 1000")
           .sort_values("total_revenue", ascending=False))

print(revenue.to_string(index=False))


'''
Output:

  genre  total_revenue
   Tech           3600
Science           1500
Fiction           1400

'''