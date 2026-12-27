import math
def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    nCk = math.comb(n,k)
    pk = math.pow(p,k)
    pk_one = math.pow((1-p),(n-k))
    pmf = nCk*pk*pk_one
    cdf = 0
    for i in range(0,k+1):
        cdf += math.comb(n,i)*math.pow(p,i)*math.pow((1-p),(n-i))
        
    return {"pmf":pmf,"cdf":cdf}