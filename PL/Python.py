import pandas as pd
import matplotlib.pyplot as plt

data = [
    {"Name": "Ali", "Age": 20, "Score": 85},
    {"Name": "Sara", "Age": 22, "Score": 90},
    {"Name": "Omar", "Age": 19, "Score": 78}
]

df = pd.DataFrame(data)

# حسابات
mean_score = df["Score"].mean()
max_score = df["Score"].max()

print("Mean Score:", mean_score)
print("Max Score:", max_score)

# رسم بياني
plt.figure()
plt.bar(df["Name"], df["Score"])

plt.title("Student Scores")
plt.xlabel("Name")
plt.ylabel("Score")

plt.axhline(mean_score, color='blue', linestyle='--', label='Mean')

plt.axhline(max_score, color='red', linestyle='--', label='Max')

plt.legend()

plt.show()