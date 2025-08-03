# -*- coding: utf-8 -*-
"""
Created on Thu Jun 10 10:19:16 2021

@author: cesar
"""

# Definicion de funciones
def mi_funcion():
  print("Esta es una funcion")

def mensaje():
  print("Aviso, se avisa que no habrá aviso hasta nuevo aviso.")

def menu():
  print("\n\nMenú de operaciones\n"
  +"1) suma numeros\n"
  +"2) resta numeros\n"
  +"3) multiplica numeros\n"
  +"4) divide numeros\n"
  +"0) salir\n"
  +"-----------------------")

def suma(a,b): #Funcion suma
  return (a+b)

def resta(a,b):
  return(a-b)

def multiplica(a,b):
  return(a*b)

def divide(a,b):
  return(a/b)

# Programa Principal
print ("Inicio del programa ...")
#print ("Invocando a la rutina:mi_funcion ...")
#mi_funcion()
#print ("Invocando a la rutina:mensaje")
#mensaje()
#print ("Presentando el menu principal ...")
continua=True
while continua:
 menu()
 opc=int(input("Dame la opcion: "))
 if (opc != 0 and opc <= 4):
   num1=int(input("Dame el primer numero: "))
   num2=int(input("Dame el segundo numero: "))
   print(f"\nValor del 1er numero: {num1}\nValor del 2do numero: {num2}")
 if opc==1:
      print ("Suma:", suma(num1,num2))
 elif opc==2:
    print ("Resta:", resta(num1,num2))
 elif opc==3:
    print ("Multiplica:",multiplica(num1,num2))
 elif opc==4:
    print ("Divide:",divide(num1,num2))
 elif opc==0:
      continua=False
 else:
      print ("Opcion incorrecta")
print ("Fin del programa")