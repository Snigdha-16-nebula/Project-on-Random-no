import numpy as np
import matplotlib.pyplot as plt

# Generate random 2D array
data = np.random.rand(50, 2)  # 1000 points in 2D space

# Save the data to a text file
filename = 'random_data.txt'
np.savetxt(filename, data)

print(f"Random data saved to {filename}")

# Plotting the histogram
plt.figure(figsize=(8, 6))
plt.hist2d(data[:, 0], data[:, 1], bins=30, cmap='Blues')
plt.colorbar(label='Counts in bin')
plt.title('2D Histogram of Random Data')
plt.xlabel('X axis')
plt.ylabel('Y axis')
plt.grid(True)
plt.show()
