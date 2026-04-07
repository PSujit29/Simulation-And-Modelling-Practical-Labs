import scipy.stats as stats
import numpy as np

def gap_test(data, low, high, alpha=0.05):
    # 1. Identify numbers in range [low, high]
    is_in_range = [(low <= x <= high) for x in data]
    
    # 2. Calculate gap lengths
    gaps = []
    current_gap = 0
    found_first = False
    
    for val in is_in_range:
        if val:
            if found_first:
                gaps.append(current_gap)
            found_first = True
            current_gap = 0
        elif found_first:
            current_gap += 1

    if len(gaps) < 5:
        return "Insufficient gaps for a reliable test."

    # 3. Define Bins (Grouping gaps to ensure Expected Frequency >= 5)
    # We'll group gaps into: 0, 1, 2, 3, 4, and "5 or more"
    num_bins = 6 
    observed_freq = np.zeros(num_bins)
    for g in gaps:
        if g < num_bins - 1:
            observed_freq[g] += 1
        else:
            observed_freq[num_bins - 1] += 1 # The "catch-all" bin
            
    total_gaps = len(gaps)
    p = high - low
    
    # 4. Calculate Expected Frequencies
    expected_freq = []
    for i in range(num_bins - 1):
        # P(Gap = i) = (1-p)^i * p
        expected_freq.append(total_gaps * ((1 - p)**i * p))
    
    # The last bin is P(Gap >= 5) = (1-p)^5
    expected_freq.append(total_gaps * ((1 - p)**(num_bins - 1)))
    
    # 5. Chi-Square Test
    chi_sq_stat, p_value = stats.chisquare(observed_freq, f_exp=expected_freq)
    
    print(f"Total Gaps: {total_gaps}")
    print(f"Observed: {observed_freq}")
    print(f"Expected: {[round(x, 2) for x in expected_freq]}")
    print(f"P-Value: {p_value:.4f}")
    
    if p_value < alpha:
        print("Result: Reject H0 (Non-independent)")
    else:
        print("Result: Fail to reject H0 (Independent)")

# Test with a larger dataset for better results
if __name__ == "__main__":
    np.random.seed(42)
    large_data = np.random.random(100) # 100 random numbers
    gap_test(large_data, 0.2, 0.5)
