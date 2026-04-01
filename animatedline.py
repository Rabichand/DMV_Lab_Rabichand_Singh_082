import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

fig, ax = plt.subplots()
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)

line, = ax.plot([], [], lw=2)

x_data, y_data = [], []

def update(frame):
    x_data.append(frame)
    y_data.append(frame)   

    line.set_data(x_data, y_data)
    return line,

ani = FuncAnimation(fig, update, frames=np.linspace(0, 10, 50), interval=100)

plt.title("Animated Line Graph")
plt.show()