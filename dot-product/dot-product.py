import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    # Write code here
    x = np.array(x)
    y = np.array(y)
    x_y = np.multiply(x,y)
    return np.sum(x_y)
