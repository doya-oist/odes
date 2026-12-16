# third.py
# third-order linear ODE

import numpy as np

# Right-hand-side function of the ODE
def dynamics(y, t, a):
    """third-order ODE:
        d3y/dt3 = a[0]*d2y/dt2 + a[1]*dy/dt + a[2]*y + a[3]
    """
    yt, dydt, d2ydt2 = y
    return np.array([dydt, d2ydt2, a[0]*d2ydt2 + a[1]*dydt + a[2]*yt + a[3]])

# Default parameters
parameters = [-0.1, -1, -1, 0]

# Default initial state: [y, dy/dt, d2y/dt2]
initial_state = [-1, 0, 0]
