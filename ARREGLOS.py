# -*- coding: utf-8 -*-
"""
Created on Fri Apr 16 10:26:55 2021
USO DE ARREGLOS INGRESADOS POR EL TECLADOS
@author: cesar
"""
nums=[]
print ("Cuantos numero tendra el arreglo:")
total= int (input())

#cada elemento del teclado lo agregara al arregl0
for elemento in range(total):
    
  print("Dame un numero: ")
  item=int(input())
  
  nums.append(item)
print(nums)
nums.sort()
print(nums)
