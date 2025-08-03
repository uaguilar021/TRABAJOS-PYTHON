# -*- coding: utf-8 -*-
"""
Created on Mon Oct 25 09:07:24 2021

@author: cesar
"""

import numpy as np
import matplotlib.pyplot as plt
def sigmoid(x):
 
    y=1/(1+np.exp(-x))
    #dy=y*(1-y)
    return y
 
 
def plot_sigmoid():
    # param: punto de inicio, punto final, espaciado
    x = np.arange(-8, 8, 0.2)
    y = sigmoid(x)
    plt.plot(x, y)
    plt.show()
 
 
if __name__ == '__main__':
    plot_sigmoid()