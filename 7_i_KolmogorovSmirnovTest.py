import numpy as np
from scipy import stats

# Sample data
data = np.array([1.2, 1.5, 1.8, 2.0, 2.3, 2.5, 2.8, 3.0])

# Calculate mean and standard deviation to test against a fitted normal distribution
mean = np.mean(data)
std = np.std(data, ddof=1)

# Perform KS test with specific distribution parameters
ks_statistic, p_value = stats.kstest(data, 'norm', args=(mean, std))

print(f"KS Statistic: {ks_statistic:.4f}")
print(f"P-value: {p_value:.4f}")

# Interpretation
alpha = 0.05
if p_value < alpha:
    print("Result: Reject H0 (Data is not normally distributed)")
else:
    print("Result: Fail to reject H0 (Data appears normally distributed)")
