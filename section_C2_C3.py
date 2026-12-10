
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parent
gym = pd.read_csv(ROOT / "gym.csv")

# C2(a): remove outer spaces and convert plan to Title Case.
gym["plan"] = gym["plan"].str.strip().str.title()

# C2(b): fill missing visits with median of the SAME plan using groupby + transform.
plan_medians = gym.groupby("plan")["visits"].transform("median")
missing_members = gym.loc[gym["visits"].isna(), "member"].tolist()
fill_values = gym.loc[gym["visits"].isna(), ["member", "plan"]].copy()
fill_values["filled_visits"] = plan_medians[gym["visits"].isna()].values
gym["visits"] = gym["visits"].fillna(plan_medians)
print("C2(b) — Members filled and values:")
print(fill_values.to_string(index=False))

# C2(c): datetime, month name, days between joining and 1 Dec 2026.
gym["join_date"] = pd.to_datetime(gym["join_date"])
gym["join_month"] = gym["join_date"].dt.month_name()
gym["days_member"] = (pd.Timestamp("2026-12-01") - gym["join_date"]).dt.days

# C2(d): fee per visit and plan summary.
gym["fee_per_visit"] = (gym["fee"] / gym["visits"]).round(2)
plan_summary = (gym.groupby("plan", sort=False)
                .agg(members=("member", "count"),
                     avg_visits=("visits", "mean"),
                     total_fee=("fee", "sum"))
                .assign(avg_visits=lambda d: d["avg_visits"].round(2))
                .sort_values("total_fee", ascending=False, kind="stable"))
print("\\nC2(d) — Plan summary:")
print(plan_summary.to_string())

# C2(e): pivot count; fill absent combinations with zero.
pivot = pd.pivot_table(gym, index="join_month", columns="plan",
                       values="member", aggfunc="count", fill_value=0)
month_order = ["July", "August", "September", "October", "November", "December"]
pivot = pivot.reindex(month_order).fillna(0).astype(int)
print("\\nC2(e) — Join month x plan member count:")
print(pivot.to_string())

gym.to_csv(ROOT / "gym_cleaned_C2.csv", index=False)

# C3: one 2x2 figure using the cleaned DataFrame from C2(a)-(b).
fig, axes = plt.subplots(2, 2, figsize=(12, 9))
fee_by_plan = gym.groupby("plan")["fee"].sum().sort_values(ascending=False)
axes[0, 0].bar(fee_by_plan.index, fee_by_plan.values)
axes[0, 0].set_title("Total Fee per Plan")
axes[0, 0].set_xlabel("Plan")
axes[0, 0].set_ylabel("Total Fee")

sns.histplot(data=gym, x="age", ax=axes[0, 1], color="C0")
axes[0, 1].set_title("Age Distribution")
axes[0, 1].set_xlabel("Age")

sns.scatterplot(data=gym, x="age", y="visits", hue="plan", ax=axes[1, 0])
axes[1, 0].set_title("Age vs Visits by Plan")
axes[1, 0].set_xlabel("Age")
axes[1, 0].set_ylabel("Visits")

sns.boxplot(data=gym, x="plan", y="visits", ax=axes[1, 1])
axes[1, 1].set_title("Visits per Plan")
axes[1, 1].set_xlabel("Plan")
axes[1, 1].set_ylabel("Visits")

fig.tight_layout()
fig.savefig(ROOT / "gym_report.png", dpi=160)
plt.close(fig)

total_fee = gym.groupby("plan")["fee"].sum()
avg_visits = gym.groupby("plan")["visits"].mean()
print("\\nC3(f) — Highest total fee:", total_fee.idxmax(), int(total_fee.max()))
print("C3(f) — Highest average visits:", avg_visits.idxmax(), round(avg_visits.max(), 2))
print("\\nSaved gym_cleaned_C2.csv and gym_report.png")


#output

'''
C2(b) — Members filled and values:
member plan  filled_visits
 Kunal Gold           22.0
  Isha Gold           22.0
\nC2(d) — Plan summary:
          members  avg_visits  total_fee
plan                                    
Platinum        2        26.5      10000
Gold            3        22.0       9000
Silver          3        11.0       4500
\nC2(e) — Join month x plan member count:
plan        Gold  Platinum  Silver
join_month                        
July           1         0       1
August         1         0       1
September      1         1       0
October        0         1       1
November       0         0       0
December       0         0       0
\nC3(f) — Highest total fee: Platinum 10000
C3(f) — Highest average visits: Platinum 26.5

'''