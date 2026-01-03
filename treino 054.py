#Crie um programa que leia o ano de nascimento
#De 7 pessoas, no final, mostre quantas pessoas
#Não atingiram a maioridade, e quantas já são maiores

import time

print("Iremos pedir o ano de nascimento de 7 pessoas")

time.sleep(2)


print("Iremos ver também quantas são de maiores, e quantas não não atingiram maioridade")

A = 0
B = 0

for C in range(7):
    D = int(input("Digite o ano: "))
    if 2026 - D >= 18:
        A+= 1
    elif 2026 - D < 18:
        B+=1
print(f"{A} pessoas são de maiores, Pessoas são de menores: {B}")