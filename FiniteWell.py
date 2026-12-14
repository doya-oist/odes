# Modification of second.py
# second-order linear ODE for Schrodinger equation with finite potential well.
# 2026-12 by Matthew S. De Ocampo

import numpy as np

# Right-hand-side function of the ODE
def dynamics(y, t, a):
    """Schrodinger equation:
    d2psi/dx2 = (2m/hbar^2)*(V(x)-E)*psi"""
    psi, dpsidx = y

    E, V0, L, m, hbar = a
    V = -V0 if abs(t) < L/2 else 0

    return np.array([dpsidx, (2*m/hbar**2)*(V-E)*psi])

# Default parameters
parameters = [-5, 10, 2, 1, 1]

# Default initial state
initial_state = [1, 0]