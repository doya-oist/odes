# barometric.py
# Hydrostatic pressure variation with altitude z for an isothermal ideal gas
# dp/dz = -(M * g / (R * T)) * p
# Dec. 2026 by Amina Fatikhova

import numpy as np

# Right-hand-side function of the ODE
# Note: in odes.py, 'y' is pressure p (kPa) and 't' is altitude z (km)

def dynamics(y, t, a):
    """Isothermal ideal gas pressure ODE: dp/dz = -(M*g / (R*T)) * p"""
    g, M, R, T = a
    # Scale factor 1000 converts altitude z from meters to kilometers
    return -(M * g / (R * T)) * 1000.0 * y

# Default parameters:
# g = 9.81 m/s^2 (gravity)
# M = 0.02896 kg/mol (molar mass of dry air)
# R = 8.314 J/(mol*K) (universal gas constant)
# T = 288.0 K (homogeneous temperature, ~15 C)
parameters = [9.81, 0.02896, 8.314, 288.0]

# Default initial state: Sea-level atmospheric pressure (101.325 kPa)
initial_state = 101.325
