import pandas as pd
import matplotlib.pyplot as plt

# ---------- Data (adjusted for clearer visual separation) ----------
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr"],
    "Math": [10, 18, 25, 30],
    "Science": [25, 30, 38, 45],
    "English": [40, 45, 50, 60]
}

df = pd.DataFrame(data)

# ---------- Plot ----------
plt.figure(figsize=(8, 5))

plt.plot(df["Month"], df["Math"], marker='o', linewidth=2, label="Math")
plt.plot(df["Month"], df["Science"], marker='o', linewidth=2, label="Science")
plt.plot(df["Month"], df["English"], marker='o', linewidth=2, label="English")

plt.title("Monthly Scores (Raw Data)")
plt.xlabel("Month")
plt.ylabel("Score")

plt.ylim(0, 65)  
plt.grid(alpha=0.3)
plt.legend()

plt.tight_layout()
plt.show()