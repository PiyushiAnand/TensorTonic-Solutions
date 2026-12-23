import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    # pass
    x_np = np.array(x)
    p_np = np.array(p)
    prod = np.dot(x_np,p_np)
    return prod