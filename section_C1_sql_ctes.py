from pathlib import Path
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parent
books = pd.read_csv(ROOT / "books.csv")
sales = pd.read_csv(ROOT / "sales.csv")
con = sqlite3.connect(":memory:")
books.to_sql("books", con, index=False, if_exists="replace")
sales.to_sql("sales", con, index=False, if_exists="replace")

query_a = """
WITH book_sales AS (
    SELECT b.book_id, b.title, b.genre,
           SUM(s.qty) AS units,
           SUM(s.qty * b.price) AS revenue
    FROM books b
    JOIN sales s ON s.book_id = b.book_id
    GROUP BY b.book_id, b.title, b.genre
),
stats AS (
    SELECT AVG(revenue) AS avg_revenue,
           SUM(revenue) AS total_revenue
    FROM book_sales
)
SELECT bs.title, bs.genre, bs.units, bs.revenue,
       ROUND(100.0 * bs.revenue / st.total_revenue, 2) AS share_pct
FROM book_sales bs CROSS JOIN stats st
WHERE bs.revenue > st.avg_revenue
ORDER BY bs.revenue DESC;
"""
print("C1(a) — Sold books above average book revenue:")
print(pd.read_sql_query(query_a, con).to_string(index=False))

query_b = """
WITH book_sales AS (
    SELECT b.book_id, b.title, SUM(s.qty * b.price) AS revenue
    FROM books b JOIN sales s ON s.book_id=b.book_id
    GROUP BY b.book_id, b.title
),
stats AS (
    SELECT AVG(revenue) AS avg_revenue, SUM(revenue) AS total_revenue
    FROM book_sales
)
SELECT * FROM stats;
"""
print("\\nC1(b) — Average and total revenue:")
print(pd.read_sql_query(query_b, con).to_string(index=False))

# C1(c): aggregate FILTER avoids WHERE as explicitly requested.
query_c = """
SELECT COUNT(*) FILTER (WHERE payment IS NULL) AS missing_payment_sales
FROM sales;
"""
print("\\nC1(c) — Sales with missing payment:")
print(pd.read_sql_query(query_c, con).to_string(index=False))
con.close()

#output
'''
C1(a) — Sold books above average book revenue:
        title   genre  units  revenue  share_pct
Python Basics    Tech      4     1800      25.35
 Data Stories    Tech      3     1800      25.35
  Space Facts Science      3     1500      21.13
\nC1(b) — Average and total revenue:
 avg_revenue  total_revenue
      1420.0           7100
\nC1(c) — Sales with missing payment:
 missing_payment_sales
                     2
                     '''