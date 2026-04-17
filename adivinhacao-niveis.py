import random

print("Bem-vindo ao jogo de adivinhação!")
print("Escolha a dificuldade: Fácil, Médio ou Difícil")

# Pede ao usuário para escolher a dificuldade
dificuldade = input("Digite a dificuldade: ").strip().lower()

# Define o intervalo e o número máximo de tentativas com base na dificuldade
if dificuldade == "fácil":
    numero_secreto = random.randint(1, 10)
    max_tentativas = 5
elif dificuldade == "médio":
    numero_secreto = random.randint(1, 50)
    max_tentativas = 7
elif dificuldade == "difícil":
    numero_secreto = random.randint(1, 100)
    max_tentativas = 10
else:
    print("Dificuldade inválida! Definindo como Fácil por padrão.")
    numero_secreto = random.randint(1, 10)
    max_tentativas = 5

print(f"Tente adivinhar o número que estou pensando. Você tem {max_tentativas} tentativas.")

# Loop do jogo
for tentativa in range(max_tentativas):
    while True:
        try:
            palpite = int(input(f"Tentativa {tentativa + 1}/{max_tentativas}. Digite seu palpite: "))
            break
        except ValueError:
            print("Por favor, digite um número válido.")

    if palpite == numero_secreto:
        print(f"Parabéns! Você acertou o número em {tentativa + 1} tentativas.")
        break
    elif palpite < numero_secreto:
        print("Quase lá! Tente um número maior.")
    else:
        print("Quase lá! Tente um número menor.")

    if tentativa == max_tentativas - 1:
        print(f"Suas tentativas acabaram. O número era {numero_secreto}.")

print("Fim do jogo!")
