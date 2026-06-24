import random


def jogo_adivinhacao():
    print("=== JOGO DE ADIVINHAÇÃO ===")
    print("Tente adivinhar o número entre 1 e 10")

    numero_secreto = random.randint(1, 10)
    tentativas = 0

    while True:
        chute = int(input("Digite seu palpite: "))
        tentativas += 1

        if chute == numero_secreto:
            print(f"Acertou! O número era {numero_secreto}")
            print(f"Tentativas: {tentativas}")
            break

        elif chute < numero_secreto:
            print("Muito baixo")

        else:
            print("Muito alto")


jogo_adivinhacao()
