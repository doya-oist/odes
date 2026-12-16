# vdp.py
# van der Pol oscillator
# Dec. 2018 by Kenji Doya

import numpy as np

# Right-hand-side function of the ODE
def dynamics(y, t, mu=1.):
    """van der Pol oscillator:
        d2y/dt2 = mu*(1 - y**2)*dy/dt - y"""
    y1, y2 = y
    return np.array([y2, mu*(1 - y1**2)*y2 - y1])

# Default parameters
parameters = 1.

# Default initial state
initial_state = [1, 0]
