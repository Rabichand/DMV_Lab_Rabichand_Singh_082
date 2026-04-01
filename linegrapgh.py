import matplotlib.pyplot as plt

n = int(input("Enter number of data points: "))

x = []
y = []

print("Enter X values:")
for i in range(n):
    val = float(input(f"X[{i+1}]: "))
    x.append(val)

print("Enter Y values:")
for i in range(n):
    val = float(input(f"Y[{i+1}]: "))
    y.append(val)

plt.plot(x, y, marker='o')

plt.title("Line Graph from User Input")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")

plt.grid()

plt.show()