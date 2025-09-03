import matplotlib.pyplot as plt
import numpy as np
import time

def random_walk_2d(steps, delay=0.1):
    # Initialize the starting point
    x, y = [0], [0]
    
    # Define possible movements
    movements = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    for _ in range(steps):
        dx, dy = movements[np.random.randint(0, 4)]
        x.append(x[-1] + dx)
        y.append(y[-1] + dy)
        
        # Clear the plot
        plt.clf()
        
        # Plot the walk so far
        plt.plot(x, y, marker='o')
        plt.xlim(min(x) - 1, max(x) + 1)
        plt.ylim(min(y) - 1, max(y) + 1)
        plt.title("2D Random Walk")
        
        # Display the plot
        plt.draw()
        plt.pause(delay)
        
    plt.grid(true)    
    plt.show()

# Parameters
steps = 50
delay = 0.1

# Run the random walk
random_walk_2d(steps, delay)
