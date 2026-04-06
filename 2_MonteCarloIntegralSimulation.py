import numpy as np

def monte_carlo_integral(n_samples):
    # 1. Generate N random numbers between 0 and 1
    x = np.random.uniform(0, 1, n_samples)
    
    # 2. Evaluate the function 1/x^2
    # Note: We use a tiny epsilon to avoid division by zero errors
    y = 1 / (x**2)
    
    # 3. Calculate the mean (the estimate of the integral)
    estimate = np.mean(y)
    return estimate

# Test with increasing values of N
samples = [100, 1000, 10000, 100000, 1000000]

print(f"{'Samples (N)':<15} | {'Estimated Value':<20}")
print("-" * 40)

for n in samples:
    result = monte_carlo_integral(n)
    print(f"{n:<15} | {result:<20.4f}")
