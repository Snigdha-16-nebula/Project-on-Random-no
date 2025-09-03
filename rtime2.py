import numpy as np
import matplotlib.pyplot as plt
import time

# Read the data from the text file
data = np.loadtxt('random_data.txt')

# Initialize the plot
plt.ion()  # Turn on interactive mode
fig, ax = plt.subplots()
line, = ax.plot(data[:, 0], data[:, 1], 'b-')

# Plot with delay
for i in range(1, len(data)):
    line.set_xdata(data[:i, 0])
    line.set_ydata(data[:i, 1])
    ax.relim()
    ax.autoscale_view()
    fig.canvas.draw()
    fig.canvas.flush_events()
    time.sleep(0.1)  # 0.1 second delay

plt.ioff()  # Turn off interactive mode
plt.show()
