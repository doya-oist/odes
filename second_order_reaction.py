# second_order_reaction.py

def dynamics(y, t, a):
    """Second-order reaction: dy/dt = -k*y**2"""
    return -a[0]*y**2

# Default parameters
parameters = [0.1]

# Default initial state
initial_state = 1.0