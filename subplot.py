import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]

fig, ax = plt.subplots(2, 2)  

ax[0, 0].plot(x, [10, 20, 30, 40, 50])
ax[0, 0].set_title("Line Plot")

ax[0, 1].bar(x, [5, 15, 25, 35, 45])
ax[0, 1].set_title("Bar Chart")

ax[1, 0].scatter(x, [2, 4, 6, 8, 10])
ax[1, 0].set_title("Scatter Plot")

ax[1, 1].hist([50, 40, 30, 20, 10])
ax[1, 1].set_title("Histogram")

plt.tight_layout()
plt.show()