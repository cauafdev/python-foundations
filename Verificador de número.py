def verificar_numero():
    print("=== VERIFICADOR DE NÚMERO ===")

    num = int(input("Digite um número inteiro: "))

    # Par ou ímpar
    if num % 2 == 0:
        print("O número é PAR")
    else:
        print("O número é ÍMPAR")

    # Positivo, negativo ou zero
    if num > 0:
        print("O número é POSITIVO")
    elif num < 0:
        print("O número é NEGATIVO")
    else:
        print("O número é ZERO")


verificar_numero()
