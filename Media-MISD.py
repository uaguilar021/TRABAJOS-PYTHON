# -*- coding: utf-8 -*-
"""
Created on Thu Apr 15 10:22:51 2021

@author: cesar
"""

import numpy as np
MisdatosC=[]
print ("Cuantos numero tendra el arreglo:")
total= int (input())
for x in range(total):
    
  print("Dame un numero: ")
  item=int(input())
  
  MisdatosC.append(item)
print(MisdatosC)
print("Media:",np.mean(MisdatosC))
print("Mediana:",np.median(MisdatosC))
print("Q1:",np.percentile(MisdatosC,25))
print("Q2:",np.percentile(MisdatosC,50))
print("Q3:",np.percentile(MisdatosC,75))
print("Varianza:",np.var(MisdatosC))
print("Des est:",np.std(MisdatosC))
print("LI:",MisdatosC[0])
total=len(MisdatosC)
print("LS:",(MisdatosC[total-1]))
print("Rango:",MisdatosC[total-1]-MisdatosC[0])