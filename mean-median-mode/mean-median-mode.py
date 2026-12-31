from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    x = np.array(x)
    unique, idx, counts = np.unique(x, return_index=True, return_counts=True)
    return {
        "mean" : np.mean(x),
        "median" : np.median(x),
        "mode" : x[idx[np.argmax(counts)]]
    }