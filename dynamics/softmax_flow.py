import numpy as np
from theory.fisher_softmax import softmax

def softmax_flow(z, eta=0.1):
    """
    Simple dissipative flow on logits.
    """
    return z - eta * z

def step(z, eta=0.1):
    z_new = softmax_flow(z, eta)
    return z_new, softmax(z_new)
