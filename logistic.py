# logistic.py
# Logistic model of bacterial growth
# By Danah Kim

import numpy as np

# Right-hand-side function of the ODE
def dynamics(y, t, a):
    """Logistic growth: dy/dt = r*y*(1-y/K)"""
    r = a[0]
    K = a[1]
    return r*y*(1-y/K)

# Default parameters
parameters = [0.5, 1.0]

# Default initial state
initial_state = 0.01
