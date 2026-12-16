"""Logistic growth ODE for the ODE simulator."""

def dynamics(y, t, a):
    """Return dy/dt = r*y*(1-y/K), with a = [r, K]."""
    r, carrying_capacity = a
    return r * y * (1 - y / carrying_capacity)

parameters = [0.5, 1.0]
initial_state = 0.1
