import matplotlib.pyplot as plt

channels = ["Facebook", "Instagram", "TikTok", "Google"]

ads = [50, 40, 60, 30]
cost = [500, 400, 450, 600]
conversions = [80, 70, 65, 90]
revenue = [1200, 1000, 900, 1500]

# cumulative bottoms
bottom1 = ads
bottom2 = [ads[i] + cost[i] for i in range(len(ads))]
bottom3 = [bottom2[i] + conversions[i] for i in range(len(ads))]

plt.bar(channels, ads, label="Ads")
plt.bar(channels, cost, bottom=ads, label="Cost")
plt.bar(channels, conversions, bottom=bottom2, label="Conversions")
plt.bar(channels, revenue, bottom=bottom3, label="Revenue")

plt.legend()
plt.show()