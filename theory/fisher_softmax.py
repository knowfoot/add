import numpy as np

def softmax(z):
    z = z - np.max(z)
    expz = np.exp(z)
    return expz / np.sum(expz)

def fisher_metric(p):
    """
    Fisher information metric on the probability simplex.
    Diagonal in the natural coordinates.
    """
    return np.diag(1.0 / p)

def fisher_norm(dp, p):
    """
    Fisher norm: ||dp||_F^2 = sum_i (dp_i^2 / p_i)
    """
    return np.sum((dp ** 2) / p)
