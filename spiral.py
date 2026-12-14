# spiral.py
# Dec. 2026 by Satsuki Yoshida

import numpy as np
import matplotlib.pyplot as plt

# draw a spiral
t = np.linspace(0, 50, 1000)
x = t*np.sin(t)
y = t*np.cos(t)
plt.plot(x,y)
plt.axis('square')
