import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random

# Initial data
x = [random.randint(0, 50) for _ in range(10)]
y = [random.randint(0, 50) for _ in range(10)]

fig, ax = plt.subplots()

def update(frame):
    ax.clear()
    
    # Generate new random points
    new_x = [random.randint(0, 50) for _ in range(10)]
    new_y = [random.randint(0, 50) for _ in range(10)]
    
    ax.scatter(new_x, new_y)
    
    ax.set_title("Dynamic Scatter Plot")
    ax.set_xlim(0, 50)
    ax.set_ylim(0, 50)

# Animate
ani = FuncAnimation(fig, update, interval=1000)

plt.show()