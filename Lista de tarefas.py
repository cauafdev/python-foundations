def to_do_list():
    tarefas = []

    while True:
        print("\n=== TO-DO LIST ===")
        print("1 - Adicionar tarefa")
        print("2 - Ver tarefas")
        print("3 - Remover tarefa")
        print("4 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            tarefa = input("Digite a tarefa: ")
            tarefas.append(tarefa)
            print("Tarefa adicionada.")

        elif opcao == "2":
            if len(tarefas) == 0:
                print("Nenhuma tarefa cadastrada.")
            else:
                print("\nSuas tarefas:")
                for i, t in enumerate(tarefas):
                    print(f"{i + 1} - {t}")

        elif opcao == "3":
            if len(tarefas) == 0:
                print("Não há tarefas para remover.")
            else:
                for i, t in enumerate(tarefas):
                    print(f"{i + 1} - {t}")

                try:
                    indice = int(input("Número da tarefa para remover: "))
                    tarefas.pop(indice - 1)
                    print("Tarefa removida.")
                except:
                    print("Índice inválido.")

        elif opcao == "4":
            print("Encerrando...")
            break

        else:
            print("Opção inválida.")


to_do_list()
