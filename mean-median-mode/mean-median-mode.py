from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    x_np = np.array(x)
    mean = np.mean(x_np)
    med = np.median(x_np)
    vals,counts = np.unique(x_np,return_counts=True)
    mode = vals[np.argmax(counts)]
    ans  = {"mean": mean, "median": med, "mode": mode}
    return ans 