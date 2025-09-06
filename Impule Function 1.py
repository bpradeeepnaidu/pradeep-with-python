# -*- coding: utf-8 -*-
"""
Created on Sat Sep  6 14:55:56 2025

@author: User
"""

import matplotlib.pyplot as plt
import numpy as np
plt.close('all')

n=np.arange(-5,5)
l=np.size(n)
imp=np.zeros(l)
ind=np.where(n==0)
imp [ind]=1
plt.stem(n,imp)
plt.title('Impule Function')
plt.xlabel('sampler number')
plt.ylabel('Amplitude')
plt.grid(True)
plt.show()