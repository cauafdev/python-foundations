def sistema_bancario():
    saldo = 10000

    while True:
        print("\n=== SISTEMA BANCÁRIO ===")
        print("1 - Ver saldo")
        print("2 - Depositar")
        print("3 - Sacar")
        print("4 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            print(f"Saldo atual: R$ {saldo:.2f}")

        elif opcao == "2":
            valor = float(input("Valor do depósito: "))
            if valor > 0:
                saldo += valor
                print("Depósito realizado com sucesso.")
            else:
                print("Valor inválido.")

        elif opcao == "3":
            valor = float(input("Valor do saque: "))
            if valor <= 0:
                print("Valor inválido.")
            elif valor > saldo:
                print("Saldo insuficiente.")
            else:
                saldo -= valor
                print("Saque realizado com sucesso.")

        elif opcao == "4":
            print("Encerrando sistema...")
            break

        else:
            print("Opção inválida.")


sistema_bancario()
