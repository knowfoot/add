import numpy as np
from dynamics.softmax_flow import step
from theory.fisher_softmax import fisher_norm

z = np.array([4.0, 0.0, -2.0])
p_prev = None

for t in range(40):
    z, p = step(z)
    if p_prev is not None:
        dp = p - p_prev
        print(t, fisher_norm(dp, p))
    p_prev = p
