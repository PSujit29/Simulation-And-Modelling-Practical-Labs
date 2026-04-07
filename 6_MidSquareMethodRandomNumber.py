# Implement Mid-Square method to generate a sequence of Random integers
import numpy as np
# Parameters for the Mid-Square method
X0 = 1234  # Seed
# Generate 50 random numbers
random_numbers = []
X = X0
for _ in range(50):
    X_squared = X ** 2
    # Extract the middle 4 digits
    X = (X_squared // 100) % 10000
    random_numbers.append(X)
# Print the generated random numbers
print(random_numbers)