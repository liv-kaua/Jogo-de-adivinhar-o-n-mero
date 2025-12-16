#modulo para gerar o número aleatório e inteiro!
import random

#base do jogo, variáveis para dar inicio ao script, gerar de fato o numero aleatorio e jogar novamente
while True:
    numero_secreto = random.randint(1, 100) #randint 1, 100 é a função para gerar o número
    limite_tentativas = 0
    palpite = 0
    contagem_tentativas = 0
#dar a instruções e introdução ao jogo
    print("Bem vindo ao jogo da adivinhação!")
    print("Eu (computador) irei selecionar um numero aleatório entre 1 e 100!.")
    print("Você poderá escolher entre 3 dificuldades com certas quantidades de chances.\n")
    #bloco de tentativas e dificuldades
    while limite_tentativas < 11:
        print("As dificuldades são:\n1. Fácil (10 chances)\n2. Média (5 chances)\n3. Difícil (3 chances)\n")
        dificuldade = input("Escolha uma das 3 dificuldades: '1', '2' ou '3': ")
        if dificuldade == "1":
            limite_tentativas = 10
            break
        elif dificuldade == "2":
            limite_tentativas = 5
            break
        elif dificuldade == "3":
            limite_tentativas = 3
            break
        else:
            print("Entrada inválida, digite um valor numérico entre 1 a 3!")


    while palpite != numero_secreto and contagem_tentativas < limite_tentativas:
    #bloco para verificar se o palpite é igual ao numero secreto e verificar se o usuário atingiu o limite de tentativas
        try:
            palpite = int(input("Escolha um numero entre 1 e 100: "))
        except ValueError:
            print("Entrada inválida, digite um valor numérico entre 1 e 100 e inteiro!")
        else:
            contagem_tentativas += 1
            if palpite > numero_secreto:
                print("É maior que o numero secreto, tente um valor menor")
            elif palpite < numero_secreto:
               print("É menor que o numero secreto, tente um valor maior")

    if palpite == numero_secreto:
        print("Fim do jogo, você acertou o número secreto!")
        print(f"Você usou {contagem_tentativas} de {limite_tentativas} tentativas.")
    elif contagem_tentativas == limite_tentativas:
        print("Suas chances terminaram!")
        print(f"O número secreto era {numero_secreto}")

    jogar_novamente = input("Você deseja jogar novamente? Se sim, digite 's',se não , digite 'n' para sair: ")
    if jogar_novamente == "n":
        print("Fim de jogo")
        break

