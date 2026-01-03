#Faça um programa que mostre na tela uma contagem regressiva
#Para estouro de fogos de artifício
#Indo de 10 até 0
#Com uma pausa de 1 segundos entre eles
#Precisamos importar a biblioteca de Time em python

import time

print("Iremos fazer um programa de contagem regressiva para fogos de artificio")

time.sleep(2)

print("Preparado?")

for A in range(0,11,1):
    print(f"{A}")
    time.sleep(1)

print("Booomm boomm! Feliz ano novo!!!!")