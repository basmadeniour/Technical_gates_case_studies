import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

hours_studied = np.array([1, 2, 3, 4, 5, 6]).reshape(-1, 1)
scores = np.array([40, 50, 55, 65, 70, 80])


model = LinearRegression()

# تدريب الموديل (Learning from data)
model.fit(hours_studied, scores)

# التنبؤ بالقيم
predicted_scores = model.predict(hours_studied)

# رسم البيانات الأصلية (Scatter Plot)
plt.scatter(hours_studied, scores, color='blue', label='Actual Data')

# رسم خط التوقعات (Model Prediction)
plt.plot(hours_studied, predicted_scores, color='red', label='ML Line')

plt.xlabel("Hours Studied")
plt.ylabel("Score")
plt.title("Machine Learning: Study vs Score")
plt.legend()

plt.show()