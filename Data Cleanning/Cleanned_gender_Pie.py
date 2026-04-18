import pandas as pd
import matplotlib.pyplot as plt
data = {
    "Gender": ["Male", "Female", "M","M","M","M","M","M","M","M","M", "F", "male", "female", "Male", "F"]}

df = pd.DataFrame(data)

df["Gender"] = df["Gender"].str.lower().replace({
    "m": "male",
    "f": "female"
})

gender_counts = df["Gender"].value_counts()

plt.figure()
plt.pie(gender_counts, labels=gender_counts.index, autopct='%1.1f%%')
plt.title("Gender Distribution")

plt.show()