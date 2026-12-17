# cooling.py
# Newton's Law of Cooling

import numpy as np

# Right-hand-side function of the ODE
def dynamics(y, t, a):
    """Newton's Law of Cooling:
    dT/dt = -k * (T - T_env)
    """

    T = y[0]

    k = a[0]
    T_env = a[1]

    return np.array([-k * (T - T_env)])


# Default parameters
parameters = [0.1, 20]

# Default initial state
initial_state = [28]
