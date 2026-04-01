import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random

# Categories
labels = ['A', 'B', 'C', 'D']

fig, ax = plt.subplots()

def update(frame):
    ax.clear()
    
    # Generate dynamic values
    values = [random.randint(10, 50) for _ in labels]
    
    # Plot pie chart
    ax.pie(values, labels=labels, autopct='%1.1f%%')
    ax.set_title("Dynamic Pie Chart")

# Animate
ani = FuncAnimation(fig, update, interval=1000)

plt.show()