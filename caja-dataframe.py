# -*- coding: utf-8 -*-
"""
Created on Thu May 20 10:06:20 2021

@author: cesar
"""
import pandas as pd
import matplotlib.pyplot as plt
nums= pd.DataFrame({"califs": [2,10,4,9,8,9,10],"materias":["machin leanrninn","Calculo","Estadistica","Algebra","Base de datos","Finanzas","Ciencia de datos"]})
("-------[Size]--------")
(nums.size)
("-------[Count]------")
(nums.count())
("-------[Value counts]-----")
(nums.value_counts())
#("-------[moda]------")
#("moda",nums.califs.mode())
("-------[Serie]-----")
(nums)
#("-------[Describe]------")
#(nums.califs.describe())

Media=nums.califs.mean()
Min=nums.califs.min()
Max=nums.califs.max()
DesEst=nums.califs.std()
Q1=nums.califs.quantile(0.25)
Mediana=nums.califs.quantile(0.50)
Q3=nums.califs.quantile(0.75)
RI=Q3-Q1
moda=nums.califs.mode()
CoefAsim=(3*(Media-Mediana))/DesEst
#print("Cof Asi:",CoefAsim)
#//Calculo del coeficiente de asimetria
#CoefAsim = (3*(Media-Mediana))/DesEst
if (Mediana == Media):
   TipoAsim="Distribucion Simetrica"
elif ( Mediana < Media):
    TipoAsim="Distribucion Asimetrica Positiva"
else:
    TipoAsim="Distribucion Asimetrica Negativa"
    
print ("_[Datos]__")

print("-----datos----")
print(f"Media:{Media:.2f}")
print(f"Max:{Max:2d}")
print(f"Min:{Min:2d}")
print(f"Desest:{DesEst:.2f}")
print("Q1:",Q1)
print("Q2",Media)
print("Q3",Q3)
print("RI",RI)
print("Moda: ",moda)
print(f"Cof Asi:{CoefAsim: .2f}")
#print("Distribucion :")
print("-------[Diagrama caja brazos ]-----")
fig, ax= plt.subplots()
ax.boxplot(nums.califs)
plt.show()
ax.boxplot(nums.califs)
ax.set_title(TipoAsim, loc = "left", fontdict = {'fontsize':12, 'fontweight':'bold', 'color':'tab:orange'})
plt.show()

fig, ax = plt.subplots()
ax.set_title(TipoAsim, loc = "left", fontdict = {'fontsize':12, 'fontweight':'bold', 'color':'tab:blue'})
ax.violinplot(nums.califs)
plt.show()