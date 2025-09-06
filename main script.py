# -*- coding: utf-8 -*-
"""
Created on Sat Sep  6 16:53:17 2025

@author: User
"""

import numpy as np
import matplotlib.pyplot as plt

def sine_wave(A, f, phi, t):
    t = np.asarray(t, dtype=float)
    return A * np.sin(2 * np.pi * f * t + phi)

def cosine_wave(A, f, phi, t):
    t = np.asarray(t, dtype=float)
    return A * np.cos(2 * np.pi * f * t + phi)

def exponential_signal(A, a, t):
    t = np.asarray(t, dtype=float)
    return A * np.exp(a * t)


# Example usage
t = np.linspace(0, 1, 500)
s = sine_wave(1.0, 5.0, 0.0, t)
c = cosine_wave(1.0, 5.0, 0.0, t)
e = exponential_signal(1.0, 1.0, t)

print(s[:6])

plt.plot(t, s)
plt.title("Sine Wave")
plt.xlabel("Time [s]")
plt.ylabel("Amplitude")
plt.grid(True)
plt.show()

plt.plot(t, c)
plt.title("Cosine Wave")
plt.xlabel("Time [s]")
plt.ylabel("Amplitude")
plt.grid(True)
plt.show()

plt.plot(t, e)
plt.title("Exponential Signal")
plt.xlabel("Time [s]")
plt.ylabel("Amplitude")
plt.grid(True)
plt.show()
