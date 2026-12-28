import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    # Write code here
    mnp = np.array(matrix)
    if norm_type == "l1":
        ans = np.sum(np.abs(mnp),axis=axis,keepdims=True)
    elif norm_type == "l2":
        ans = np.sqrt(np.sum(mnp**2,axis=axis,keepdims=True))
    else:
        ans = np.max(np.abs(mnp),axis=axis,keepdims=True)
    return np.where(ans==0,0.0,mnp / ans)