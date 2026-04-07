# Write a program to determine interval/ confidence interval estimation for a sample of data with given population mean

import numpy as np
import scipy.stats as stats

def confidence_interval(sample_data, population_mean, confidence_level=0.95):
    if not sample_data:
        return "Sample data is empty."

    # Convert to numpy array for efficiency
    data = np.array(sample_data)
    
    # Sample mean and standard deviation
    sample_mean = np.mean(data)
    sample_std = np.std(data, ddof=1)  # Sample standard deviation
    n = len(data)
    
    # Standard error of the mean
    se = sample_std / np.sqrt(n)
    
    # Z-score for the confidence level
    z_score = stats.norm.ppf(1 - (1 - confidence_level) / 2)
    
    # Margin of error
    margin_of_error = z_score * se
    
    # Confidence interval
    lower_bound = sample_mean - margin_of_error
    upper_bound = sample_mean + margin_of_error
    
    return {
        "Sample Mean": round(sample_mean, 4),
        "Population Mean": population_mean,
        "Confidence Interval": (round(lower_bound, 4), round(upper_bound, 4)),
        "Confidence Level": f"{confidence_level*100}%"
    }

def main():
    # Example usage
    true_mean = 13
    observations = [12, 15, 14, 10, 13, 16, 11, 14]
    
    results = confidence_interval(observations, true_mean)
    print(results)

if __name__ == "__main__":
    main()