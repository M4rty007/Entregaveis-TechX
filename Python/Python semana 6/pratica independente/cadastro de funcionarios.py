
funcionarios = {}

quantidade = int(input("Quantos funcionários deseja cadastrar? "))

for i in range(quantidade):
    print(f"\nCadastro do funcionário {i + 1}")

    nome = input("Nome: ")
    cargo = input("Cargo: ")
    salario = float(input("Salário: R$ "))

    funcionarios[nome] = {
        "cargo": cargo,
        "salario": salario
    }

print("\n--- CONSULTA DE FUNCIONÁRIO ---")

consulta = input("Digite o nome do funcionário: ")

dados = funcionarios.get(consulta)

if dados:
    print("\nFuncionário encontrado!")
    print(f"Nome: {consulta}")
    print(f"Cargo: {dados['cargo']}")
    print(f"Salário: R$ {dados['salario']:.2f}")
else:
    print("Funcionário não encontrado.")
