# -*- coding: utf-8 -*-
"""
Created on Thu Apr 22 20:35:05 2021

@author: cesar
"""

import pandas as pd
data= {"Edad":[14,18,24,42,67],
       "Estatura": [165,180,176,154,175],
       "Peso": [75,82,75,60,85]
       }
cuentaMedia=0      

df=pd.DataFrame(data, index=["Alan","Beto","Carla","David","Eduardo"])
print (df.info())
print (df)
#print ("informacion de Beto:")
#print (df.loc["Beto"])
#print ("informacion de carla:")
#print (df.loc["Carla"])
#print (df["IMC"])
#print ("Columnas: IMC, estatura")
#print (df[["IMC","estatura"]])
#print ("Columnas: IMC, estatura,edad")
#print (df[["IMC","estatura","edad"]])
print("___________")
print("Estatura")
print("___________")
print(df["Estatura"])
print("Suma:",df["Estatura"].sum())
print("Cuenta:",df["Estatura"].count())
media= df["Estatura"].sum()/df["Estatura"].count()
total=df["Estatura"].count()
print("promedio",df["Estatura"].sum()/df["Estatura"].count())
print("Min",df["Estatura"].min())
print("Max",df["Estatura"].max())
print("___________")
for item in (df["Estatura"]):
    if (item>=media):
        print(item,"Esta arriba de la media")
        cuentaMedia+=1
    else:
        print(item,"Esta abajo de la media")
print("El porcentaje de alumnos que estan arriba de la media es",cuentaMedia/total*100,"%")
#Agregar Nueva serie al data frame
df["ICM"]=df["Peso"]/(df["Estatura"]*df["Estatura"])
print(df)    
print("_______________")