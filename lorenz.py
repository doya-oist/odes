# lorenz.py
# Lorenz system (chaotic attractor)
# Dec. 2026 by Hikaru Yokomori

import numpy as np

# Right-hand-side function of the ODE
def dynamics(y, t, p):
    """Lorenz system:
        dx/dt = sigma*(y - x)
        dy/dt = x*(rho - z) - y
        dz/dt = x*y - beta*z"""
    x, y_, z = y
    sigma, rho, beta = p
    return np.array([sigma*(y_ - x), x*(rho - z) - y_, x*y_ - beta*z])

# Default parameters [sigma, rho, beta]
parameters = [10., 28., 8./3.]

# Default initial state [x, y, z]
initial_state = [1., 1., 1.]
