from collections import namedtuple

# 1. Definição do molde da Coleção (Nome da estrutura e seus atributos)

Pessoa = namedtuple("Pessoa", ["nome", "idade"])

# 2. Declaração / Instanciação da coleção com os dados
usuario = Pessoa(nome="Ana", idade=25)

# 3. Acesso aos dados por nome do atributo (Abstração de dicionário/objeto)

print(usuario.nome) # Saída: Ana

# 4. Acesso aos dados por índice numérico (Comportamento de tupla)

print(usuario[1]) # Saída: 25