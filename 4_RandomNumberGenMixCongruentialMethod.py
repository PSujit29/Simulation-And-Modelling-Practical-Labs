# X0 = 11, m =100, a =5 and c =13
# generate 50 random numbers using the mixed congruential method

import numpy as np
# Parameters for the mixed congruential method
X0 = 11  # Seed
m = 100  # Modulus
a = 5    # Multiplier
c = 13   # Increment
# Generate 50 random numbers
random_numbers = []
X = X0
for _ in range(50):
    X = (a * X + c) % m
    random_numbers.append(X)
# Print the generated random numbers
print(random_numbers)


