import matplotlib.pyplot as plt

names = ["Towers", "Failures", "Maintenance"]
values = [500, 1830, 203]

plt.bar(names, values)
plt.title("Telecom Network Summary")
plt.xlabel("Category")
plt.ylabel("Count")
plt.show()