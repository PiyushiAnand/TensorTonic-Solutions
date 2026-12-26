import numpy as np
def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    mean = p
    var = p*(1-p)
    ans = []
    for xi in x:
        a = p
        if xi == 0:
            a = 1-p 
        ans.append(a)
    ans = np.array(ans)
    return {"pmf":ans,"mean":mean,"variance": var}
    # pass