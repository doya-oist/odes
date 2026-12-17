# spiral.py
# Two-dimensional spiral ODE
# Dec. 2026 by Satsuki Yoshida

import numpy as np

# Right-hand-side function of the ODE
def dynamics(y, t, a):
    """Spiral dynamics: dy/dt = a[0] * y."""
    return np.array([
        a[0] * y[0] - a[1] * y[1],
        a[1] * y[0] + a[0] * y[1],
    ])

# Default parameters: inward spiral
parameters = [-0.1, 1.0]

# Default initial state
initial_state = [1.0, 0.0]
