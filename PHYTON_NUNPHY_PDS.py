# -*- coding: utf-8 -*-
"""
Created on Mon Oct 25 22:41:15 2021

@author: cesar
"""
import pandas as pd 


df= pd.read_csv("titanic.csv")
#impirme los primeros 5 datos del data frame
print(df.head(5))
#impirme los utlimos 5 datos del data frame
print(df.tail(5))
#impirme los primeros 40 datos del data frame
print(df.head(40))

print("Desviacion est",df["Age"].std())
print("Q1:",df.Age.quantile(0.25))
print("Mediana:",df.Age.median())
print("Q2:",df.Age.quantile(0.5))
print("Q3:",df.Age.quantile(0.75))
print("RI:",df.Age.quantile(0.75)- df.Age.quantile(0.25))

df=pd.read_csv("titanic.csv")

df=pd.colums(2)
