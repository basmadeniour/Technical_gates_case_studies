import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Gender": ["Male", "Female", "M", "F", "male", "female", "Male", "F", None]
}

df = pd.DataFrame(data)


gender_counts = df["Gender"].value_counts(dropna=False)

plt.figure()
plt.pie(gender_counts, labels=gender_counts.index, autopct='%1.1f%%')
plt.title("Gender Distribution (Before Cleaning)")

plt.show()