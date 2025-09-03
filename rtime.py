# Read the array from the notepad file
import numpy as np
import matplotlib.pyplot as plt
loaded_array = np.loadtxt('data.txt')
import matplotlib.pyplot as plt

# Plot each column as a separate time series
for i in range(loaded_array.shape[1]):
    plt.plot(loaded_array[:, i], label=f'Series {i+1}')

plt.xlabel('Time')
plt.ylabel('Value')
plt.title('2D Random Number Array Time Series Plot')
plt.legend()
plt.show()

