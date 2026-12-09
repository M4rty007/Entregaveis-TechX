
class Livro:
    """Representa um livro disponível na biblioteca."""

    def __init__(self, titulo, autor):
        self._titulo = titulo
        self._autor = autor
        self._disponivel = True

    @property
    def titulo(self):
        return self._titulo

    @property
    def autor(self):
        return self._autor

    @property
    def disponivel(self):
        return self._disponivel

    def registrar_emprestimo(self):
        """Altera o estado do livro para emprestado."""
        if not self._disponivel:
            raise ValueError("Livro indisponível para empréstimo.")

        self._disponivel = False

    def registrar_devolucao(self):
        """Altera o estado do livro para disponível."""
        self._disponivel = True

    def __str__(self):
        status = "Disponível" if self._disponivel else "Emprestado"
        return f"{self._titulo} - {self._autor} ({status})"


class LivroFisico(Livro):
    """Representa um livro físico da biblioteca."""

    def __init__(self, titulo, autor, localizacao):
        super().__init__(titulo, autor)
        self.localizacao = localizacao

    def __str__(self):
        return (
            f"[Livro Físico] {self.titulo} - {self.autor} | "
            f"Estante: {self.localizacao}"
        )


class LivroDigital(Livro):
    """Representa um livro disponível em formato digital."""

    def __init__(self, titulo, autor, formato):
        super().__init__(titulo, autor)
        self.formato = formato

    def __str__(self):
        return (
            f"[Livro Digital] {self.titulo} - {self.autor} | "
            f"Formato: {self.formato}"
        )


class Usuario:
    """Representa um usuário cadastrado na biblioteca."""

    def __init__(self, nome):
        self._nome = nome
        self.emprestimos = []

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, novo_nome):
        if not novo_nome.strip():
            raise ValueError("O nome não pode ficar vazio.")

        self._nome = novo_nome

    def emprestar(self, livro):
        """Realiza o empréstimo de um livro."""
        if not livro.disponivel:
            print("Livro indisponível para empréstimo.")
            return

        livro.registrar_emprestimo()

        emprestimo = Emprestimo(self, livro)
        self.emprestimos.append(emprestimo)

        print(f"Empréstimo realizado para {self.nome}!")

    def __str__(self):
        return f"Usuário: {self.nome}"


class Emprestimo:
    """Registra o empréstimo e a devolução de um livro."""

    def __init__(self, usuario, livro):
        self.usuario = usuario
        self.livro = livro
        self._ativo = True

    @property
    def ativo(self):
        return self._ativo

    def devolver(self):
        """Realiza a devolução do livro."""
        if not self._ativo:
            print("Este empréstimo já foi finalizado.")
            return

        self.livro.registrar_devolucao()
        self._ativo = False

        print(f"Livro '{self.livro.titulo}' devolvido com sucesso!")

    def __str__(self):
        status = "Ativo" if self._ativo else "Finalizado"

        return (
            f"Empréstimo: {self.livro.titulo} | "
            f"Usuário: {self.usuario.nome} | "
            f"Status: {status}"
        )


# TESTANDO O SISTEMA

# Criando livros
livro1 = LivroFisico(
    "Dom Casmurro",
    "Machado de Assis",
    "A3"
)

livro2 = LivroDigital(
    "O Pequeno Príncipe",
    "Antoine de Saint-Exupéry",
    "PDF"
)

# Criando usuário
usuario1 = Usuario("João Pedro")

# Exibindo catálogo
print("\n--- CATÁLOGO DA BIBLIOTECA ---")

livros = [livro1, livro2]

for livro in livros:
    print(livro)

# Realizando empréstimo
print("\n--- EMPRÉSTIMO ---")

usuario1.emprestar(livro1)

# Exibindo empréstimos
print("\n--- EMPRÉSTIMOS DO USUÁRIO ---")

for emprestimo in usuario1.emprestimos:
    print(emprestimo)

# Realizando devolução
print("\n--- DEVOLUÇÃO ---")

usuario1.emprestimos[0].devolver()

# Verificando disponibilidade
print("\n--- SITUAÇÃO FINAL ---")
print(livro1)
