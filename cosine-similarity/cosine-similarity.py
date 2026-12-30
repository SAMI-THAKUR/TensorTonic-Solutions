import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    a_b_dot = np.sum(np.multiply(a,b))
    L_a = np.sqrt(np.sum(np.pow(a,2)))
    L_b = np.sqrt(np.sum(np.pow(b,2)))
    if(L_a*L_b==0): 
        return 0
    return a_b_dot/(L_a*L_b)