# pato_no.py
# Patrick's ODE with tanh term
# Dec. 2018 by Kenji Doya

import numpy as np

# Right-hand-side function of the ODE
def dynamics(y, t, a):
    """Patrick's ODE: dy/dt = a[0]*y + a[1] - tanh(a[1]*y)"""
    return a[0]*y + a[1] - np.tanh(a[1]*y)

# Default parameters
parameters = [-0.6, 1]

# Default initial state
initial_state = -1.5
