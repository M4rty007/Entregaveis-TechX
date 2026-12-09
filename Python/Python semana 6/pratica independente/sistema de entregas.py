
from collections import Counter
import heapq

entregas = []
heap = []
contador = 0

print("--- SISTEMA DE ENTREGAS DELIVERYMAX ---")

quantidade = int(input("Quantas entregas deseja cadastrar? "))

for i in range(quantidade):
    print(f"\nEntrega {i + 1}")

    nome = input("Nome do cliente: ")
    bairro = input("Bairro: ")

    prioridade = int(input(
        "Prioridade (1=Urgente, 2=Normal): "
    ))

    if prioridade in [1, 2]:

        entrega = {
            "nome": nome,
            "bairro": bairro,
            "prioridade": prioridade
        }

        entregas.append(entrega)

        contador += 1

        heapq.heappush(
            heap,
            (prioridade, contador, entrega)
        )

    else:
        print("Prioridade inválida! Entrega não cadastrada.")

# Contagem de entregas por bairro

bairros = [e["bairro"] for e in entregas]

contagem = Counter(bairros)

print("\n--- QUANTIDADE DE ENTREGAS POR BAIRRO ---")

for bairro, qtd in contagem.items():
    print(f"{bairro}: {qtd} entrega(s)")

# Atendimento da entrega mais urgente

print("\n--- ENTREGA A SER ATENDIDA ---")

if heap:
    prioridade, contador, entrega = heapq.heappop(heap)

    print(f"Cliente: {entrega['nome']}")
    print(f"Bairro: {entrega['bairro']}")
    print(f"Prioridade: {entrega['prioridade']}")
else:
    print("Não existem entregas cadastradas.")
