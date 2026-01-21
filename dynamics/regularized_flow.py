import numpy as np
from theory.fisher_softmax import softmax

def regularized_flow(z, eta=0.1, epsilon=1e-2):
    """
    Fisher-stabilized logits flow preventing boundary collapse.
    """
    p = softmax(z)
    correction = epsilon * (1.0 / (p + 1e-12))
    return z - eta * z + correction

def step(z, eta=0.1, epsilon=1e-2):
    z_new = regularized_flow(z, eta, epsilon)
    return z_new, softmax(z_new)
