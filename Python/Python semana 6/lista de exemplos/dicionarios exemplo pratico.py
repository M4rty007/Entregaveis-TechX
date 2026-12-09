# 1. Criação do dicionário

usuario = {
    "login": "ana_silva",
    "status": "Inativo", 
    "nivel": "Editor"
}

# 2. Uso do .get() para verificar se uma chave existe
# Se não existir, retorna o valor padrão "Não informado"

email = usuario.get("email", "Não informado")
print(f"E-mail do usuário: {email}")

# Saída: Não informado
# 3. Uso do .update() para atualizar dados e adicionar

# novos campos
usuario.update({
    "status": "Ativo", # Modifica o status existente
    "email": "ana@email.com" # Adiciona uma nova chave
})

#4. Uso do .keys() e .values() para listar informações básicas

print(f"Campos do perfil: {list(usuario.keys())}")
print(f"Dados salvos: {list(usuario.values())}")

# 5. Uso do .items() para percorrer e exibir o perfil completo de forma bonita
print("\n--- PERFIL ATUALIZADO ---")
for chave, valor in usuario.items():
    print(f"{chave.capitalize()}: {valor}")

# 6. Uso do .pop() para remover uma credencial sensível antes de exibir dados públicos
# Remove a chave e guarda o valor removido nivel_removido = usuario.pop("nivel")

print(f"\nNível '{nivel_removido}' removido por segurança.")

# 7. Uso do .clear() para deslogar e limpar a sessão do usuário usuario.clear()

print(f"Sessão encerrada. Dados atuais: {usuario}")

# Saída: {}