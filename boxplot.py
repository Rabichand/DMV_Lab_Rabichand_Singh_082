import matplotlib.pyplot as plt

data = [
    [12, 15, 14, 10, 18],
    [20, 22, 19, 17, 16]
]

labels = ['Group 1', 'Group 2']

plt.boxplot(data, labels=labels)

plt.title("Boxplot with Labels")
plt.ylabel("Values")

plt.show()