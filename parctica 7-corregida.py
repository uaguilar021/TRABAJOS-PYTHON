# -*- coding: utf-8 -*-
"""
Created on Mon May  3 10:24:08 2021

@author: cesar
"""

import pandas as pd
cuentaarriba=0
cuentaabajo=0
data={"Edad":[14,18,24,42,67,71],
      "Nombre":["Ana","Beto","Carlos","David","Ernerso","Fausto"]
      }
df=pd.DataFrame(data)

#agregar nueva serie al data frame
df["FCM"]=(208.75-df["Edad"]*0.73)
print (df)
total=df["FCM"].count()
media=df["FCM"].sum()/total
print("Suma:",df["FCM"].sum())
print("Cuenta:",total)

print("promedio:",df["FCM"].sum()/total)
print("Min:",df["FCM"].min())
print("Max:",df["FCM"].max())
print("____")
for item in (df["FCM"]):
    if (item >=media):
        print (item,"Esta arriba de la media")
        cuentaarriba+=1
    else:
        print(item,"Esta abajo de la media")
        cuentaabajo+=1
        
print("El porcentaje arriba de la media es",(cuentaarriba/total)*100,"%")        
print("El porcentaje abajo de la media es",(cuentaabajo/total)*100,"%")        

