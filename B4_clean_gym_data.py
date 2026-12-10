from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
gym = pd.read_csv(ROOT / "gym.csv")

gym["plan"] = gym["plan"].str.strip().str.title()
print("Cleaned plan counts:")
print(gym["plan"].value_counts())

median_used = gym["visits"].median()
gym["visits"] = gym["visits"].fillna(median_used)

print("\nMedian used:", median_used)
print("Median after filling:", gym["visits"].median())
print("Mean after filling:", gym["visits"].mean())

'''
Output:

Cleaned plan counts:
Gold        3
Silver      3
Platinum    2
Name: plan, dtype: int64

Median used: 18.5
Median after filling: 18.5
Mean after filling: 18.125

'''