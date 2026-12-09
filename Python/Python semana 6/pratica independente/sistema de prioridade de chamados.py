
# Prática Independente 3 - Sistema de Prioridade de Chamados

import heapq

fila = []
contador = 0

while True:
    print("\n--- SISTEMA DE CHAMADOS INFOHELP ---")
    print("1 - Registrar chamado")
    print("2 - Atender próximo chamado")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        descricao = input("Descrição do chamado: ")

        prioridade = int(input(
            "Prioridade (1=Urgente, 2=Importante, 3=Normal): "
        ))

        if prioridade in [1, 2, 3]:
            contador += 1

            heapq.heappush(
                fila,
                (prioridade, contador, descricao)
            )

            print("Chamado registrado com sucesso!")
        else:
            print("Prioridade inválida!")

    elif opcao == "2":
        if fila:
            chamado = heapq.heappop(fila)

            prioridade = chamado[0]
            descricao = chamado[2]

            print("\n--- CHAMADO ATENDIDO ---")
            print(f"Descrição: {descricao}")
            print(f"Prioridade: {prioridade}")
        else:
            print("Não existem chamados pendentes.")

    elif opcao == "3":
        print("Encerrando sistema...")
        break

    else:
        print("Opção inválida!")
