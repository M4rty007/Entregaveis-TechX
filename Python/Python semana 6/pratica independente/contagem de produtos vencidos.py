from collections import Counter

produtos = []

quantidade = int(input("Quantos produtos foram vendidos? "))

for i in range(quantidade):
    produto = input(f"Nome do produto {i + 1}: ")
    produtos.append(produto)

contagem = Counter(produtos)

print("\n--- RESUMO DE VENDAS ---")

for produto, qtd in contagem.items():
    print(f"{produto}: {qtd} unidade(s) vendida(s)")

print("\n--- PRODUTO MAIS VENDIDO ---")

mais_vendido = contagem.most_common(1)

if mais_vendido:
    print(f"{mais_vendido[0][0]}: {mais_vendido[0][1]} unidade(s)")
