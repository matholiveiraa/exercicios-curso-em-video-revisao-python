#Faça um programa que leia o peso de cinco pessoas
#No final, mostre qual foi o maior e o menor peso lidos

import time

print("Iremos fazer um programa que lerá o peso de 5 pessoas")

time.sleep(2)

print("Também iremos dizer qual foi o maior peso o menor lido")

contador = []


for Z in range(5):
    A=int(input("Digite o peso: "))
    contador.append(A)
valor_maximo = max(contador)

valor_minimo = min(contador)

print(f"Valor maximo: {valor_maximo}")
print(f"Valor minimo: {valor_minimo}")


