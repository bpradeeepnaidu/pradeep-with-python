# -*- coding: utf-8 -*-
"""
Created on Sat Sep  6 14:54:59 2025

@author: User
"""

import numpy as np
import matplotlib.pyplot as plt 
n=np.arange(-5,5)
l=np.size(n)
step=np.zeros(l)
ind=np.where(n>=0)
step [ind]=1
plt.stem(n,step,)
plt.title('Unit Step Function')
plt.xlabel('sampler number')
plt.ylabel('Amplitude')
plt.grid(True)
plt.show()