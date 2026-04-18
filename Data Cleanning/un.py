import pandas as pd
import matplotlib.pyplot as plt

# ---------- Raw messy data ----------
data = {
    "Age": [25, None, -5, 30, 25, 200, 28, 27, None],
    "Salary": [5000, 6000, 7000, 1000000, 5000, 7000, 6500, 7000, 6200]
}

df = pd.DataFrame(data)

# ---------- WRONG ANALYSIS (no cleaning) ----------
age_salary = df.groupby("Age")["Salary"].mean()

print("=== WRONG AGE-SALARY RELATION (MESSY DATA) ===")
print(age_salary)

# ---------- WRONG VISUAL ----------
plt.figure(figsize=(7,4))

plt.bar(age_salary.index.astype(str), age_salary.values, color="red")

plt.title("Average Salary by Age (BEFORE CLEANING - MISLEADING)")
plt.xlabel("Age")
plt.ylabel("Average Salary")

plt.xticks(rotation=45)

plt.show()