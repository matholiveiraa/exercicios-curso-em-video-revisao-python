#Desenvolva um programa que leia seis numeros inteiros
#Mostre apenas os valores daqueles que foram pares
#Se o valor digitado for impar, desconsidere ele!

import time

print("Iremos fazer um programa que lê seis numeros inteiros")

time.sleep(2)

print("Iremos ler 6 numeros inteiros, mas iremos somar apenas os pares, caso for impar, não!!")

time.sleep(2)

print("Vamos lá?")

time.sleep(2)


par = 0

for Z in range(6):
    A = int(input("Digite os valores: "))
    if A % 2 == 0:
        par+=A

print(f"O valor total é: {par}")
