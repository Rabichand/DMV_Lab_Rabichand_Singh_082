import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random

categories = ['A', 'B', 'C', 'D', 'E']
values = [10, 20, 15, 25, 18]

fig, ax = plt.subplots()

def update(frame):
    ax.clear()
    
    new_values = [v + random.randint(-5, 5) for v in values]
    
    ax.bar(categories, new_values)
    ax.set_title("Dynamic Bar Chart")
    ax.set_ylim(0, 40)

ani = FuncAnimation(fig, update, interval=1000)

plt.show()