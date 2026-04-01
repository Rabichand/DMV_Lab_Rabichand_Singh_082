import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

fig, ax = plt.subplots()
ax.set_xlim(-2, 2)
ax.set_ylim(-2, 2)

line, = ax.plot([], [])

def update(frame):
    theta = np.linspace(0, frame, 100)
    x = np.cos(theta)
    y = np.sin(theta)
    line.set_data(x, y)
    return line,

ani = FuncAnimation(fig, update, frames=np.linspace(0, 2*np.pi, 100), interval=50)

plt.title("Animated Circle")
plt.show()