
import numpy as np

def dynamics(y, t, a):
    """pendulum dynamics
    m:mass, l:length, mu:damping, g:gravity"""
    theta, omega = y
    m, l, mu, g = a

    d_omega = - mu / (m * l**2) * omega - g / l * np.sin(theta) 

    return np.array([omega, d_omega])

# Default parameters
parameters = [1, 1, 1, 9.8]

# Default initial state
initial_state = [np.pi/2, 0]
