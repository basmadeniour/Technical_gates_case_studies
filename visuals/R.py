import matplotlib.pyplot as plt
import numpy as np

channels = ["Facebook", "Instagram", "TikTok", "Google"]
cost = np.array([500, 400, 450, 600])
revenue = np.array([1200, 1000, 900, 1500])

# Scatter plot
plt.scatter(cost, revenue)

# Add labels
for i, ch in enumerate(channels):
    plt.text(cost[i], revenue[i], ch)

# ROI line (example: ROI = 2 → Revenue = 2 * Cost)
x_vals = np.linspace(min(cost)-50, max(cost)+50, 100)
y_vals = 2 * x_vals
plt.plot(x_vals, y_vals)

plt.xlabel("Cost")
plt.ylabel("Revenue")

plt.show()