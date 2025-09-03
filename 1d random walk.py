import random
import matplotlib.pyplot as plt

def random_walk_1d(steps):
    position = 0
    positions = [position]
    for _ in range(steps):
        step = random.choice([-1, 1])
        position += step
        positions.append(position)
    return positions

# Simulate a random walk of 1000 steps
steps = 1000
positions = random_walk_1d(steps)

# Plot the random walk
plt.plot(positions, '-')
plt.xlabel('Step')
plt.ylabel('Position')
plt.title('1D Random Walk')
plt.grid(True)
plt.show()
