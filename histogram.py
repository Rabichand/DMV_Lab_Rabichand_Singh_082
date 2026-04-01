import matplotlib.pyplot as plt

# Sample data
data = [10, 20, 20, 30, 30, 30, 40, 40, 50]

# Create histogram
plt.hist(data, bins=5)

# Add title and labels
plt.title("Histogram Example")
plt.xlabel("Value")
plt.ylabel("Frequency")

# Show grid
plt.grid()

# Display the chart
plt.show()