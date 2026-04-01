import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 25, 30]

plt.scatter(x, y)

plt.title("Static Scatter Plot")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")

plt.grid()

plt.show()