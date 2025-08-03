# -*- coding: utf-8 -*-
"""
Created on Wed Apr 28 08:44:31 2021
programa que calcula que el 68% de la muestra se encuentre:
    media- des y media+des
@author: cesar
"""
import numpy as np
players= [180,191,183,200,199,187,183,188,191,201]
#val1=media-std
#val2+std
total=0
media= np.median(players)
DesE= np.std(players)
valini=media-DesE
valfin=media+DesE
print("media:"+str(media))
print("Desviacion est:"+str(DesE))
print("valor inicia:"+str(valini))
print("valor final:"+str(valfin))
for altura in players:
    if(altura >= valini)and (altura<=valfin):
        total+=1
print("El numero de jugadores es:",total)
numslista=len(players)
porcentaje=(total/numslista)*100
print("el porcentaje es",porcentaje,"%")
