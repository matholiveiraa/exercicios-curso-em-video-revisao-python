#Mostre uma Tabuada de um número
#Que o usúario escolher
#Utilizando laço for

import time

print("Faremos um programa que você irá digitar um valor")

time.sleep(1)

print("E faremos a sua tabuada até 10 vezes")

time.sleep(2)

print("Preparado?")

time.sleep(2)

A = 0

N=int(input("Digite o valor da tabuada que deseja: "))

for C in range (N, N*10+1, N):
    A+=1
    print(f"{N} X {A} = {C}")