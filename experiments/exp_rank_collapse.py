import numpy as np
from dynamics.softmax_flow import step
from theory.rank_metrics import effective_rank

z = np.array([5.0, 1.0, -1.0, -3.0])
for t in range(50):
    z, p = step(z)
    print(t, p, effective_rank(p))
