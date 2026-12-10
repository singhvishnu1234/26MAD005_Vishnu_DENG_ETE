from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

ROOT = Path(__file__).resolve().parent
gym = pd.read_csv(ROOT / "gym.csv")
gym["plan"] = gym["plan"].str.strip().str.title()
gym["visits"] = gym["visits"].fillna(gym["visits"].median())

plt.figure(figsize=(7, 5))
sns.scatterplot(data=gym, x="age", y="visits", hue="plan")
plt.title("Gym Members: Age vs Visits")
plt.xlabel("Age")
plt.ylabel("Visits")
plt.tight_layout()
plt.savefig(ROOT / "B6_age_vs_visits.png", dpi=150)
plt.close()

