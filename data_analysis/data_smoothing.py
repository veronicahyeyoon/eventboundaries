import numpy as np
from scipy.ndimage import gaussian_filter1d

# gaussian smoothing, sigma_seconds 2.0 = gaussian stedv spans 2 sec
def gaussian_smoothing(first_signal, sigma_seconds = 2.0):
    sigma_ms = sigma_seconds * 1000     
    gaussian_smoothed_signal = gaussian_filter1d(first_signal.astype(float), sigma = sigma_ms)
    return gaussian_smoothed_signal
