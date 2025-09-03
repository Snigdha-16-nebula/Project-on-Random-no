import numpy as np
import matplotlib.pyplot as plt

def random_walk_2d(steps):
    # Initialize starting position
    x, y = [0], [0]

    for _ in range(steps):
        # Randomly choose a direction: 0=right, 1=up, 2=left, 3=down
        direction = np.random.randint(0, 4)
        
        if direction == 0:
            x.append(x[-1] + 1)
            y.append(y[-1])
        elif direction == 1:
            x.append(x[-1])
            y.append(y[-1] + 1)
        elif direction == 2:
            x.append(x[-1] - 1)
            y.append(y[-1])
        elif direction == 3:
            x.append(x[-1])
            y.append(y[-1] - 1)

    return x, y

# Parameters
num_steps = 1000000

# Perform the random walk
x, y = random_walk_2d(num_steps)

# Plotting the random walk
plt.figure(figsize=(10, 10))
plt.plot(x, y,'-')
plt.title("2D Random Walk in a lattice")
plt.xlabel("X Position")
plt.ylabel("Y Position")
plt.grid(True)
plt.show()
