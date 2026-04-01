import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random

data = [random.randint(1, 100) for _ in range(20)]

fig, ax = plt.subplots()

def update(frame):
    ax.clear()
    
    new_data = [random.randint(1, 100) for _ in range(20)]
    
    ax.hist(new_data, bins=10)
    
    ax.set_title("Dynamic Histogram")
    ax.set_xlabel("Value")
    ax.set_ylabel("Frequency")

ani = FuncAnimation(fig, update, interval=1000)

plt.show()