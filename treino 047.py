#Crie um programa que mostre na tela
#Todos os números pares 
#No intervalo de 1 e 50.


import time

print("Iremos fazer um programa que irá mostrar todos os números pares!")

time.sleep(2)

print("De 1 a 50!")

time.sleep(2)

for C in range (0,50+1):
    if C % 2 == 0:
        print(f"{C}")