import numpy as np
import matplotlib.pyplot as plt
import time

# Step 1: Generate random numbers and save them to a Notepad text file
#random_numbers = np.random.rand(100)
#np.savetxt('random_numbers.txt', random_numbers)

# Step 2: Read the data from the text file
data = np.loadtxt('data.txt')

# Step 3: Calculate the cumulative sum
cumulative_sum = np.cumsum(data)

# Step 4: Plot the time series with a delay
plt.ion()  # Turn on interactive mode
fig, ax = plt.subplots()

for i in range(len(cumulative_sum)):
    ax.clear()  # Clear the plot
    ax.plot(cumulative_sum[:i+1])  # Plot up to the current point
    plt.xlabel('Time')
    plt.ylabel('Cumulative Sum')
    plt.title('Time Series Plot with Cumulative Sum')
    plt.draw()  # Draw the plot
    plt.pause(0.1)  # Pause for delay

plt.ioff()
plt.show()
