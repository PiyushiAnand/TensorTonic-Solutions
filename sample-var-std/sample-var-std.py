import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    n = len(x)
    x_np = np.array(x)
    mean = np.mean(x_np)
    var = 0
    for i in range(0,n):
        var += (x[i]-mean)**2
    var = var / (n-1)
    std_dev = math.sqrt(var)
    return {"variance": var, "standard_deviation": std_dev}
    # pass