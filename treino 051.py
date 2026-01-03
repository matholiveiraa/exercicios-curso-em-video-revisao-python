#Desenvolva um programa que leia o primeiro termo e a razão de uma P.A
#No final mostre os 10 primeiros termos dessa progressão

#Lembrando tipo 2 5 8 11, a razão dela é 3

import time

print("Iremos fazer um programa de Progressão aritmética")

time.sleep(2)

print("Ele pedirá o termo inicial e lhe mostrará os 10 primeiros termos da progressão")

time.sleep(2)

termoinicial = int(input("Digite o termo inicial: "))
razao = int(input("Digite o valor da razão: "))
pa10 = termoinicial + (9 * razao)

time.sleep(2)

print("Iremos lhe mostrar até o decimo valor da p.a")

time.sleep(1)

contador = 0

for A in range(termoinicial, pa10+1, razao):
    contador += 1
    print(f"A{contador} = {A}")