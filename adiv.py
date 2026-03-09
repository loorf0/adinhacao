import random

# DIFICULDADE
while True:
    print("\n--- SELECIONE A DIFICULDADE ---")
    print(" 1    Facil")
    print(" 2    Médio")
    print(" 3    Dificil")
    print(" 4    Não quero sou beta")
    
    # Removida a "/" que causava erro de sintaxe
    opcao = int(input("Digite a opção desejada (1 a 4): "))

    if opcao == 1:
        print("Selecionado facil")
        tentativas = 1
        errou = True
        sorteio_max = 10
        tentativas_max = 5
        numero = random.randint(0, sorteio_max)
        break # IMPORTANTE: Sair do loop de escolha para iniciar o jogo
    elif opcao == 2:
        print("Selecionado médio")
        tentativas = 1
        errou = True
        sorteio_max = 25
        tentativas_max = 5
        numero = random.randint(0, sorteio_max)
        break
    elif opcao == 3:
        print("Selecionado dificil")
        tentativas = 1
        errou = True
        sorteio_max = 100
        tentativas_max = 5
        numero = random.randint(0, sorteio_max)
        break
    elif opcao == 4:
        print("Saindo do jogo...")
        exit() # Encerra o programa se não quiser jogar
    else:
        print("Escolha inválida! Digite de 1 a 4.")

# O JOGO COMEÇA AQUI
print(f"\nO número sorteado está entre 0 e {sorteio_max}!")

while tentativas <= tentativas_max:
    print(f"\nTentativa: {tentativas} de {tentativas_max}")
    chute = int(input(f"Digite o seu chute (0 a {sorteio_max}): "))
    
    if chute == numero:
        print("Mds Você acertou! ")
        errou = False
        break
    else:
        if chute > numero:
            print("Errou! O numero é MENOR.")
        else:
            print("Errou! O numero é MAIOR.")
            
    tentativas = tentativas + 1 

if errou:
    print(f"\nACABOU! Sobra nada pro beta, o numero era: {numero}")
else:
    print("\nPelo menos isso!")

print("### FIM DO JOGO ###")
