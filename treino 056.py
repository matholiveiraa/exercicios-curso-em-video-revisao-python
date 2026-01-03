#Faça um programa que leia nome, idade, sexo
#De 4 pessoas, No final do programa mostre.

#A media de idade do grupo
#Qual o nome do homem mais velho
#Quantas mulheres tem menos de 20 anos

import time
acumuladoridade=0
maior_idadem = 0
nome_mais_velhom = ""

contadorf = 0


for C in range(4):
    N = str(input("Digite o nome: "))
    I = int(input("Digite a idade: "))
    S = str(input("Digite o sexo: ").strip().lower()) #strip.lower é para reduzir os caracteres
    time.sleep(2)

    if I > maior_idadem and (S == "masculino"):
        maior_idadem = I
        nome_mais_velhom = N

    if I < 20 and (S == "feminino"):
        contadorf += 1

    acumuladoridade+=I

print(f"A media do grupo em idade foi {acumuladoridade/4}")
print(f"A maior idade masculina é: {maior_idadem}, da pessoa chamada {nome_mais_velhom}")
print(f"{contadorf}, Mulheres são menores de 20 anos!")

