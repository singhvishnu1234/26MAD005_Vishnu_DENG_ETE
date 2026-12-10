from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
gym = pd.read_csv(ROOT / "gym.csv")
gym["plan"] = gym["plan"].str.strip().str.title()
gym["visits"] = gym["visits"].fillna(gym["visits"].median())

summary = (gym.groupby("plan", sort=False)
           .agg(
               members=("member", "count"),
               avg_age=("age", "mean"),
               total_fee=("fee", "sum"),
           )
           .assign(avg_age=lambda data: data.avg_age.round(1))
           .sort_values("total_fee", ascending=False, kind="stable"))

print(summary.to_string())


'''
Output:

          members  avg_age  total_fee
plan                                 
Platinum        2     32.5      10000
Gold            3     26.3       9000
Silver          3     31.0       4500

'''