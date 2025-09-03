import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def random_walk_3d(steps):
    # Initialize starting position
    x, y, z = [0], [0], [0]

    for _ in range(steps):
        # Randomly choose a direction: 0=right, 1=up, 2=left, 3=down, 4=forward, 5=backward
        direction = np.random.randint(0, 6)
        
        if direction == 0:
            x.append(x[-1] + 1)
            y.append(y[-1])
            z.append(z[-1])
        elif direction == 1:
            x.append(x[-1])
            y.append(y[-1] + 1)
            z.append(z[-1])
        elif direction == 2:
            x.append(x[-1] - 1)
            y.append(y[-1])
            z.append(z[-1])
        elif direction == 3:
            x.append(x[-1])
            y.append(y[-1] - 1)
            z.append(z[-1])
        elif direction == 4:
            x.append(x[-1])
            y.append(y[-1])
            z.append(z[-1] + 1)
        elif direction == 5:
            x.append(x[-1])
            y.append(y[-1])
            z.append(z[-1] - 1)

    return x, y, z

# Parameters
num_steps = 1000

# Perform the random walk
x, y, z = random_walk_3d(num_steps)

# Plotting the random walk
fig = plt.figure(figsize=(10, 10))
ax = fig.add_subplot(111, projection='3d')
ax.plot(x, y, z, marker="o", markersize=2)
ax.set_title("3D Random Walk")
ax.set_xlabel("X Position")
ax.set_ylabel("Y Position")
ax.set_zlabel("Z Position")
plt.show()
