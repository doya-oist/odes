# thrid.py
# thrid-order linear ODE
# Dec. 2026 by Satoshi Kobayashi

import numpy as np

# Right-hand-side function of the ODE
def dynamics(y, t, a):
    """third-order linear ODE: dy/dt = a[0]*y**2 + a[1]y**1 + a[2]"""
    return a[0]*y**2 + a[1]*y + a[2]

# Default parameters
parameters = [-0.2, 2, 3]

# Default initial state
initial_state = -1
