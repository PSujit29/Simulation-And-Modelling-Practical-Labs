import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

def autocorrelation_test(data, lag):
    n = len(data)
    # rho_i formula for testing randomness (Linear Congruential Generators style)
    # Calculates how many pairs (i, i+lag) exist
    m = (n - 1) // lag - 1
    
    indices = np.arange(0, m + 1) * lag
    pairs_sum = np.sum(data[indices] * data[indices + lag])
    
    # Expected value and Variance for Uniform(0,1) distribution
    expected_rho = 0.25
    rho_hat = (1 / (m + 1)) * pairs_sum
    sigma_rho = np.sqrt((13 * m + 7) / (12 * (m + 1))) / 12
    
    z_score = (rho_hat - expected_rho) / sigma_rho
    return rho_hat, z_score

def main():
    data = np.array([0.12, 0.45, 0.67, 0.89, 0.23, 0.56, 0.78, 0.91, 0.34, 0.11])
    lag = 2
    
    rho, z = autocorrelation_test(data, lag)
    p_value = 2 * (1 - norm.cdf(abs(z)))

    print(f"Lag: {lag}")
    print(f"Autocorrelation (Rho): {rho:.4f}")
    print(f"Z-Statistic: {z:.4f}")
    print(f"P-Value: {p_value:.4f}")

    # Interpretation
    alpha = 0.05
    if abs(z) < norm.ppf(1 - alpha/2):
        print("Result: Fail to reject H0 (Data appears independent)")
    else:
        print("Result: Reject H0 (Evidence of autocorrelation)")

if __name__ == "__main__":
    main()
