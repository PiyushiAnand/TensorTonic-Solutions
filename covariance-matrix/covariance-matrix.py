import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here

    X_np = np.array(X)
    N = X_np.shape[0]
    mean = np.mean(X_np,axis=0)
    # print(mean)
    Xc = X_np - mean
    # print(Xc)
    cov = np.matmul(np.transpose(Xc),Xc)
    # print(cov)
    cov = cov /(N-1)
    return cov