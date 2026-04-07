# X0 = 13, m=1000, a=15 and c =7; generate 50 random numbers using the multiplicative congruential method
import numpy as np
# Parameters for the multiplicative congruential method
X0 = 13  # Seed
m = 1000  # Modulus
a = 15    # Multiplier
# Generate 50 random numbers
random_numbers = []
X = X0
for _ in range(50):
    X = (a * X) % m
    random_numbers.append(X)
# Print the generated random numbers
print(random_numbers)