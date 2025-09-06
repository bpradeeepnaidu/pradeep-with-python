# -*- coding: utf-8 -*-
"""
Created on Sat Sep  6 14:58:12 2025

@author: User
"""

import matplotlib.pyplot as plt
import numpy as np

def ramp_signal(n):
    
    return np.where(n >= 0, n, 0)

# Example usage
n = np.arange(-10, 11)  # Sample values from -10 to 10
ramp = ramp_signal(n)

# Plotting the ramp signal
plt.stem(n, ramp)
plt.title('ramp Signal')
plt.xlabel('n')
plt.ylabel('r(n)')
plt.grid(True)
plt.show()