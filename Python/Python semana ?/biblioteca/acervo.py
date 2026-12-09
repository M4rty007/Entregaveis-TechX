from abc import ABC, abstractmethod

class ItemAcervo(ABC):
    """Classe abstrata base para qualquer item emprestável de biblioteca"""

    def __init__(self, titulo: str, codigo: str):
        self._titulo = titulo
        self._codigo = codigo
        self._disponivel = True

    @property
    def titulo(self) -> str:
        return self._titulo

    @property
    def disponivel(self) -> bool:
        return self._disponivel

    @disponivel.setter
    def disponivel(self, status: bool):
        self._disponivel

    @abstractmethod
    def prazo_devolucao(self) -> int:
        """Obriga cada subclasse a definir seu prazo de devolução em dias."""
        pass

    def __str__(self) -> str:
        status = "Disponível" if self._disponivel else "Emprestado"
        return f"[{self._codigo}] {self._titulo} ({status})"

class Livro(ItemAcervo):

    def __init__(self, titulo: str, codigo: str, autor: str):
        super().__init__(titulo, codigo)
        self._autor = autor

    def prazo_devolucao(self) -> int:
        return 14

    def __str__(self) -> str:
        return f"{super().__str__()} - Autor: {self._autor}"

class Revista(ItemAcervo):

    def prazo_devolucao(self) -> int:
        return 3