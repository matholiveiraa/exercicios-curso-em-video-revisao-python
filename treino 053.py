#Crie um programa que leia a frase e diga
#Se elá é um polindromo,  desconsiderando os espaços



for C in range(1):
    Palavra =str(input("Digite a palavra: "))
    if Palavra[::-1] == Palavra: 
        #palavra[  :  : -1 ]
                # ^  ^   ^
                #início fim passo
        print(f"A palavra ao contrario é: {C}")
    else:
        print("Não é um palíndromo")
        break
