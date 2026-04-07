import numpy as np

def calculate_bias(sample_data, population_mean):
    if not sample_data:
        return "Sample data is empty."

    # Convert to numpy array for efficiency
    data = np.array(sample_data)
    
    # Point Estimation (Sample Mean)
    sample_mean = np.mean(data)
    
    # Bias calculation
    bias = sample_mean - population_mean
    
    return {
        "Point Estimate": round(sample_mean, 4),
        "Population Mean": population_mean,
        "Bias": round(bias, 4)
    }

# Example usage
true_mean = 13
observations = [12, 15, 14, 10, 13, 16, 11, 14]

results = calculate_bias(observations, true_mean)
print(results)
