import numpy as np

#percentile analysis
def agreement_percentile_analysis(gaussian_smoothed_signal, percentile = 65):
    cutoff_value_for_percentile = np.percentile(gaussian_smoothed_signal, percentile)
    peaks_above_percentile = gaussian_smoothed_signal >= cutoff_value_for_percentile
    return cutoff_value_for_percentile, peaks_above_percentile