# -*- coding: utf-8 -*-
"""
Created on Fri Apr 30 10:48:53 2021

@author: cesar
"""

import pandas as pd

data= {"Nombre":["a","b","c","d","e","f","g","h","i","j"],
       "Edad": [29,62,35,52,47,52,29,50,38,36],
       "FCM":[208.75]
       }
cuentaMedia=0      

df=pd.DataFrame(data, index=["Alan","Beto","Carla","David","Eduardo","Fernanda","Gabriela","Hector","ignacia","Jimena"])
print (df.info())
print (df)

print("___")
print("Nombre")
print("___")
print(df["Nombre"])
print("Suma:",df["Edad"].sum())
print("Cuenta:",df["Edad"].count())
media= df["Edad"].sum()/df["Edad"].count()
total=df["Edad"].count()
print("promedio",df["Edad"].sum()/df["Edad"].count())
print("Min",df["Edad"].min())
print("Max",df["Edad"].max())
print("___")
df["FCM"]=df["FCM"]-(df["Edad"]*[0.73])
print(df)    
print("___")
for item in (df["FCM"]):
    if (item>=media):
        print(item,"Esta arriba de la media")
        cuentaMedia+=1
    else:
        print(item,"Esta abajo de la media")
print("El porcentaje de alumnos que estan arriba de la media es",cuentaMedia/total*100,"%")
print("El porcentaje de alumnos que estan abajo de la media es",cuentaMedia/total*100,"%")
