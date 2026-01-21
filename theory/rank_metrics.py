import numpy as np

def effective_rank(p, eps=1e-12):
    """
    Effective support size.
    """
    return np.sum(p > eps)

def min_probability(p):
    return np.min(p)

def entropy(p):
    p_safe = p[p > 0]
    return -np.sum(p_safe * np.log(p_safe))
