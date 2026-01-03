#Faça um programa que leia um número inteiro
#Diga se ele é ou não um número primo

#Um número primo é um número natural maior que 1 que possui exatamente dois divisores: 1 e ele mesmo.
#Exemplos: 2, 3, 5, 7, 11

import time

print("Iremos fazer um programa que verá se um número é primo ou não!")

time.sleep(2)

print("Lembrando Um número primo é um número natural maior que 1 que possui exatamente dois divisores: 1 e ele mesmo.")

time.sleep(1)

print("Exemplos: 2, 3, 5, 7, 11")

time.sleep(2)

A = int(input("Digite o valor para vermos se é primo ou não: "))

for B in range(1):
    if (A > 1) and (A % A == 0) and (A % 2 != 0):
        print(f"{A}, Parabéns ele é um número primo!!")
    elif A == 2:
        print("2 é um número primo!")
    else:
        print(f"Que pena, o número: {A}, não é primo!")
        break
