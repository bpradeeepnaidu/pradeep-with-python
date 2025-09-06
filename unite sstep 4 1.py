# -*- coding: utf-8 -*-
"""
Created on Sat Sep  6 17:08:17 2025

@author: User
"""

import numpy as np
import matplotlib.pyplot as plt

# ----------- Signals -----------
u = lambda n: (n >= 0).astype(int)          # unit step
d = lambda n: (n == 0).astype(int)          # unit impulse
r = lambda n: np.where(n >= 0, n, 0)        # ramp
sine = lambda A, f, phi, t: A*np.sin(2*np.pi*f*t + phi)
cosine = lambda A, f, phi, t: A*np.cos(2*np.pi*f*t + phi)

# Improved shift: zero padding for positive shift
def shift(x, k):
    y = np.zeros_like(x)
    if k >= 0:
        y[k:] = x[:-k]  # shift right, pad left with zeros
    else:
        y[:k] = x[-k:]  # shift left, pad right with zeros
    return y

# ----------- Tasks -----------

# 1. Unit step & impulse
n = np.arange(-10, 10)
plt.subplot(2,1,1)
plt.stem(n, u(n))
plt.title("Unit Step")
plt.subplot(2,1,2)
plt.stem(n, d(n))
plt.title("Unit Impulse")
plt.tight_layout()
plt.show()

# 2. Sine wave
t = np.linspace(0, 1, 1000)
x = sine(2, 5, 0, t)
plt.plot(t, x)
plt.title("Sine Wave (A=2, f=5Hz)")
plt.grid()
plt.show()

# 3. Time shift
plt.plot(t, x, label="Original")
plt.plot(t, shift(x, 5), label="Shifted +5 samples")
plt.legend()
plt.title("Time Shift")
plt.grid()
plt.show()

# 4. Addition of unit step + ramp
plt.stem(n, u(n) + r(n))
plt.title("Unit Step + Ramp")
plt.show()

# 5. Multiply sine & cosine
plt.plot(t, sine(1, 5, 0, t) * cosine(1, 5, 0, t))
plt.title("Sine × Cosine")
plt.grid()
plt.show()
