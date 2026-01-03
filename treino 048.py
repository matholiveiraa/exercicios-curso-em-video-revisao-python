#Faça um programa que calcule
#A soma entre todos os número impares
#Que são multiplos de três
#E que se encontram no intervalo de 1 até 500

import time

print("Iremos fazer um programa que calcule apenas os números impares")

time.sleep(2)

print("Que são apenas multiplos de 3")
print("No intervalo de 1 e 500")

time.sleep(3)

print("Vamos?!")

time.sleep(1)

contador=0

for C in range (0, 500):
    if C % 2 != 0 and (C % 3 == 0):
        contador+=C
        print(f"{C}")

time.sleep(2)
print(f"A soma deles seria: {contador}")

