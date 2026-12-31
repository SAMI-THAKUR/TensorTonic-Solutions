import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    x = np.array(x)
    x_mean = np.mean(x)
    (x_x_mean) = x - x_mean
    s_2 = np.sum(np.pow(x_x_mean,2))/(len(x)-1)
    s = np.sqrt(s_2)
    return {
        "variance" : s_2,
        "standard_deviation" : s
    }