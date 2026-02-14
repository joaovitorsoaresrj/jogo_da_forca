import os
import random
from palavras import lista_palavras

palavras = lista_palavras
palavra_secreta = random.choice(palavras)
conferir = ""
letras_acertadas = ""
numeros_tentativas = 0
continuar = ""
erros = []

bem_vindo = "Bem-vindo ao jogo da forca"
print("-"*len(bem_vindo))
print(bem_vindo)
print("-"*len(bem_vindo))

while True:

    letra_digitada = input("Digite uma letra para tentar adivinhar a palavra secreta: ").lower()
    numeros_tentativas += 1

    if letra_digitada in letras_acertadas or letra_digitada in erros:
        print("Você já tentou essa letra.")
        continue

    if len(letra_digitada) > 1:
        print("Digite apenas uma letra.")
        continue

    if letra_digitada == "":
        os.system("cls") #também posso utilizar "clear"
        print("-"*len(bem_vindo))
        print(bem_vindo)
        print("-"*len(bem_vindo))
        print("Digite uma letra.")
        continue

    if letra_digitada in palavra_secreta:
        os.system("cls") #também posso utilizar "clear"
        print(f"A letra {letra_digitada} está na palavra.")
        letras_acertadas += letra_digitada
    else:
        os.system("cls") #também posso utilizar "clear"
        print(f"A letra {letra_digitada} NÃO está na palavra.")
        erros.append(letra_digitada)

    palavra_formada = ""
    for letra_secreta in palavra_secreta:
        if letra_secreta in letras_acertadas:
            palavra_formada += letra_secreta
        else:
            palavra_formada += " _ "

    print(f"Progresso da palavra: {palavra_formada}")

    if palavra_formada == palavra_secreta:
        os.system("cls") #também posso utilizar "clear"
        print("Você ganhou!! parabéns!!!")
        print(f"A palavra era {palavra_secreta}")
        print(f"Número de tentativas: {numeros_tentativas}")


        while True:
            continuar = input("Deseja encontrar outra palavra no jogo da forca (s/n) ? ")
            if continuar == "s":
                os.system("cls") #também posso utilizar "clear"
                palavras = lista_palavras
                palavra_secreta = random.choice(palavras)
                conferir = ""
                letras_acertadas = ""
                numeros_tentativas = 0
                break
            elif continuar == "n":
                os.system("cls") #também posso utilizar "clear"
                print("Obrigado por jogar!")
                exit()
            else:
                print("Comando inválido")
            continue