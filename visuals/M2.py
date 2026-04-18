import pandas as pd
import matplotlib.pyplot as plt

# ---------- Data ----------
data = {
    "Gender": ["Male", "Female"],
    "Total_Customers": [1000, 250],
    "Purchased": [250, 230]
}

df = pd.DataFrame(data)

# ---------- Conversion Rate ----------
df["Conversion_Rate"] = df["Purchased"] / df["Total_Customers"]

# ---------- Console Output ----------
print("=== RAW DATA ===")
print(df)

print("\n=== INSIGHT ===")

male_share_wrong = df["Purchased"][0] / df["Purchased"].sum() * 100
print(f"Male share based on raw purchases (misleading): {male_share_wrong:.2f}%")

print("\nCorrect Conversion Rates:")
print(df[["Gender", "Conversion_Rate"]])

# ---------- Visualization ----------
plt.figure(figsize=(12, 5))

# 1️⃣ Wrong view (counts only - misleading)
plt.subplot(1, 2, 1)
plt.bar(df["Gender"], df["Purchased"], color=["blue", "pink"])
plt.title("Wrong View: Purchases Count")
plt.ylabel("Number of Purchases")
plt.ylim(0, max(df["Purchased"]) + 50)

# 2️⃣ Correct view (conversion rate)
plt.subplot(1, 2, 2)
plt.bar(df["Gender"], df["Conversion_Rate"], color=["blue", "pink"])
plt.title("Correct View: Conversion Rate")
plt.ylabel("Rate")
plt.ylim(0, 1)

plt.tight_layout()
plt.show()
