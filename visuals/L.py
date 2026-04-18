import pandas as pd
import matplotlib.pyplot as plt

# ---------- Data (Adjusted for clearer separation) ----------
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr"],
    "Math": [10, 15, 25, 30],
    "Science": [20, 30, 35, 40],
    "English": [5, 10, 20, 35]
}

df = pd.DataFrame(data)

# ---------- Normalization ----------
df_norm = df.copy()

for col in ["Math", "Science", "English"]:
    df_norm[col] = (df[col] - df[col].min()) / (df[col].max() - df[col].min())

# ---------- Plot ----------
plt.figure(figsize=(8, 5))

plt.plot(df_norm["Month"], df_norm["Math"], marker='o', linewidth=2, label="Math")
plt.plot(df_norm["Month"], df_norm["Science"], marker='o', linewidth=2, label="Science")
plt.plot(df_norm["Month"], df_norm["English"], marker='o', linewidth=2, label="English")

plt.title("Monthly Performance Comparison (After Normalization)")
plt.xlabel("Month")
plt.ylabel("Normalized Score (0 → 1)")
plt.ylim(0, 1.05)

plt.grid(alpha=0.3)
plt.legend()

plt.tight_layout()
plt.show()