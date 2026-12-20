import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    ans = 0
    #make np array of a
    a_np = np.array(a)
    b_np = np.array(b)
    if np.linalg.norm(a_np) == 0 or np.linalg.norm(b_np) ==0:
        return 0
    ans =  np.dot(a,b)/(np.linalg.norm(a_np)*np.linalg.norm(b_np))
    return ans
    #make np array of b 
    #find cosine