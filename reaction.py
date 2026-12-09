# Consecutive first-order reactions

import numpy as np

def dynamics(y, t, a):
    """Consecutive reaction: A -> B -> C"""
    A, B, C = y
    k1, k2 = a

    return np.array([
        -k1*A,
        k1*A - k2*B,
        k2*B
    ])

# Default parameters
parameters = [1.0, 0.5]

# Default initial state
initial_state = [1, 0, 0]
