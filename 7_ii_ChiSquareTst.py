#  (ii) Chi-Square Test

import numpy as np
from scipy.stats import chisquare
# Observed frequencies
observed = np.array([15, 20, 25])
# Expected frequencies (assuming equal distribution)
expected = np.array([20, 20, 20])
# Perform the Chi-Square test
chi2_statistic, p_value = chisquare(f_obs=observed, f_exp=expected)
print(f"Chi-Square Statistic: {chi2_statistic}")
print(f"P-value: {p_value}")
# Interpretation
alpha = 0.05
if p_value < alpha:
    print("Reject the null hypothesis: The observed distribution is significantly different from the expected distribution.")
else:
    print("Fail to reject the null hypothesis: The observed distribution is not significantly different from the expected distribution.")
    