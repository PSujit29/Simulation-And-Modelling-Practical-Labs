import numpy as np
from scipy.stats import chi2

def poker_test(data, m=5):
    n = len(data)
    num_blocks = n // m
    blocks = data[:num_blocks * m].reshape(num_blocks, m)
    
    # Count how many unique digits are in each block
    # e.g., [1, 2, 1] has 2 unique digits
    unique_counts = [len(np.unique(block)) for block in blocks]
    
    # Observed frequencies for 'k' unique digits (from 1 to m)
    observed = np.zeros(m)
    for count in unique_counts:
        observed[count - 1] += 1

    # Standard expected probabilities for m=3 (All same, Pair, All diff)
    # For m=5, these Stirling numbers of the second kind are used.
    # Simplified example for m=3:
    if m == 3:
        # P(1 unique) = 10/1000 = 0.01
        # P(2 unique) = (10 * 9 * 3) / 1000 = 0.27
        # P(3 unique) = (10 * 9 * 8) / 1000 = 0.72
        expected_probs = np.array([0.01, 0.27, 0.72])
    else:
        # You'd need a general formula for probabilities for other 'm' values
        raise NotImplementedError("Probabilities only mapped for m=3 in this snippet.")

    expected = expected_probs * num_blocks
    chi_stat = np.sum((observed - expected)**2 / expected)
    
    return chi_stat, m - 1


def main(): 
    data = np.array([0.12, 0.45, 0.67, 0.89, 0.23, 0.56, 0.78, 0.91, 0.34, 0.11])
    m = 3
    
    chi_stat, df = poker_test(data, m)
    p_value = 1 - chi2.cdf(chi_stat, df)

    print(f"Chi-Square Statistic: {chi_stat:.4f}")
    print(f"Degrees of Freedom: {df}")
    print(f"P-Value: {p_value:.4f}")

    # Interpretation
    alpha = 0.05
    if p_value > alpha:
        print("Result: Fail to reject H0 (Data appears random)")
    else:
        print("Result: Reject H0 (Evidence of non-randomness)")

if __name__ == "__main__":
    main()