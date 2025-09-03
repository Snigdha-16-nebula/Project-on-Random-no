import matplotlib.pyplot as plt

# Step 1: Read the data from the file
data_file = 'random_array.csv'
data = []

try:
    with open(data_file, 'r') as file:
        for line in file:
            try:
                data.append(float(line.strip()))
            except ValueError:
                continue
except FileNotFoundError:
    print(f"Error: The file {data_file} was not found.")
    exit()

# Step 2: Check if data was read correctly
if len(data) == 0:
    print("Error: No valid data points found in the file.")
else:
    print(f"Successfully read {len(data)} data points.")

    # Step 3: Plot the histogram
    plt.figure(figsize=(10, 6))
    plt.hist(data, bins=50, alpha=0.75, color='blue', edgecolor='black')
    plt.title('Histogram of Data')
    plt.xlabel('Value')
    plt.ylabel('Frequency')
    plt.grid(True)
    plt.show()
