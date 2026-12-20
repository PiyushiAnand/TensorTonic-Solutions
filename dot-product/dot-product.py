def dot_product(x, y):
    ans=0
    n = len(x)
    for i in range(0,n):
        ans += x[i]*y[i]
    return ans