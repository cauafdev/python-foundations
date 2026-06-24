def calculadora():
    print("=== CALCULADORA BÁSICA ===")

    num1 = float(input("Digite o primeiro número: "))
    operacao = input("Digite a operação (+, -, *, /): ")
    num2 = float(input("Digite o segundo número: "))

    if operacao == "+":
        resultado = num1 + num2

    elif operacao == "-":
        resultado = num1 - num2

    elif operacao == "*":
        resultado = num1 * num2

    elif operacao == "/":
        if num2 == 0:
            print("Erro: divisão por zero não existe.")
            return
        resultado = num1 / num2

    else:
        print("Operação inválida.")
        return

    print(f"Resultado: {resultado}")


calculadora()
