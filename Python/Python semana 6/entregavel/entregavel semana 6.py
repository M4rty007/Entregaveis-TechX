"""
Sistema Bancário - Desafio Sprint 6.

Demonstração de POO com abstração, encapsulamento, herança,
polimorfismo, composição e métodos especiais.
"""

from abc import ABC, abstractmethod
from datetime import datetime
from decimal import Decimal, InvalidOperation
from typing import List, Optional


def converter_decimal(valor, nome="valor") -> Decimal:
    """Converte um número para Decimal e rejeita valores inválidos."""
    if isinstance(valor, bool):
        raise ValueError(f"{nome.capitalize()} deve ser numérico.")
    try:
        numero = Decimal(str(valor))
    except (InvalidOperation, ValueError, TypeError):
        raise ValueError(f"{nome.capitalize()} deve ser numérico.") from None
    if not numero.is_finite():
        raise ValueError(f"{nome.capitalize()} deve ser um número finito.")
    return numero


class Cliente:
    """Representa um cliente do banco."""

    def __init__(self, nome: str, cpf: str):
        self.nome = nome
        self.cpf = cpf
        self._contas: List["Conta"] = []

    @property
    def nome(self) -> str:
        """Retorna o nome do cliente."""
        return self._nome

    @nome.setter
    def nome(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O nome não pode ser vazio.")
        self._nome = valor.strip()

    @property
    def cpf(self) -> str:
        """Retorna o CPF do cliente."""
        return self._cpf

    @cpf.setter
    def cpf(self, valor: str) -> None:
        if not isinstance(valor, str):
            raise ValueError("O CPF deve ser informado como texto.")
        cpf_limpo = "".join(caractere for caractere in valor if caractere.isdigit())
        if len(cpf_limpo) != 11:
            raise ValueError("O CPF deve conter exatamente 11 dígitos.")
        self._cpf = cpf_limpo

    @property
    def contas(self) -> tuple:
        """Retorna as contas do cliente sem permitir alteração externa da lista."""
        return tuple(self._contas)

    def adicionar_conta(self, conta: "Conta") -> None:
        """Adiciona uma conta pertencente a este cliente."""
        if not isinstance(conta, Conta):
            raise TypeError("O objeto informado não é uma conta.")
        if conta.titular is not self:
            raise ValueError("A conta pertence a outro cliente.")
        if conta not in self._contas:
            self._contas.append(conta)

    def __str__(self) -> str:
        return f"Cliente: {self.nome} | CPF: {self.cpf} | Contas: {len(self._contas)}"

    def __repr__(self) -> str:
        return f"Cliente(nome={self.nome!r}, cpf={self.cpf!r})"

    def __eq__(self, outro) -> bool:
        if not isinstance(outro, Cliente):
            return NotImplemented
        return self.cpf == outro.cpf


class Transacao:
    """Registra uma movimentação financeira de uma conta."""

    TIPOS_VALIDOS = {"DEPOSITO", "SAQUE", "RENDIMENTO"}

    def __init__(self, tipo: str, valor, descricao: str):
        self.tipo = tipo
        self.valor = valor
        self.descricao = descricao
        self._data_hora = datetime.now()

    @property
    def tipo(self) -> str:
        """Retorna o tipo da transação."""
        return self._tipo

    @tipo.setter
    def tipo(self, valor: str) -> None:
        if not isinstance(valor, str):
            raise ValueError("O tipo da transação deve ser texto.")
        tipo = valor.strip().upper()
        if tipo not in self.TIPOS_VALIDOS:
            raise ValueError(f"Tipo inválido. Use: {', '.join(sorted(self.TIPOS_VALIDOS))}.")
        self._tipo = tipo

    @property
    def valor(self) -> Decimal:
        """Retorna o valor positivo da transação."""
        return self._valor

    @valor.setter
    def valor(self, valor) -> None:
        numero = converter_decimal(valor, "valor")
        if numero <= 0:
            raise ValueError("O valor da transação deve ser maior que zero.")
        self._valor = numero

    @property
    def descricao(self) -> str:
        """Retorna a descrição da transação."""
        return self._descricao

    @descricao.setter
    def descricao(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("A descrição não pode ser vazia.")
        self._descricao = valor.strip()

    @property
    def data_hora(self) -> datetime:
        """Retorna a data e hora de criação da transação."""
        return self._data_hora

    def __str__(self) -> str:
        data = self.data_hora.strftime("%d/%m/%Y %H:%M:%S")
        return f"{data} | {self.tipo} | R$ {self.valor:.2f} | {self.descricao}"

    def __repr__(self) -> str:
        return (
            f"Transacao(tipo={self.tipo!r}, valor={str(self.valor)!r}, "
            f"descricao={self.descricao!r})"
        )


class Conta(ABC):
    """Classe abstrata que define o comportamento comum das contas."""

    def __init__(self, numero: str, titular: Cliente, saldo_inicial=0):
        self.numero = numero
        self.titular = titular
        self.saldo = saldo_inicial
        self._transacoes: List[Transacao] = []

    @property
    def numero(self) -> str:
        """Retorna o número identificador da conta."""
        return self._numero

    @numero.setter
    def numero(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O número da conta não pode ser vazio.")
        self._numero = valor.strip()

    @property
    def titular(self) -> Cliente:
        """Retorna o titular da conta."""
        return self._titular

    @titular.setter
    def titular(self, valor: Cliente) -> None:
        if not isinstance(valor, Cliente):
            raise TypeError("O titular deve ser um objeto Cliente.")
        self._titular = valor

    @property
    def saldo(self) -> Decimal:
        """Retorna o saldo atual."""
        return self._saldo

    @saldo.setter
    def saldo(self, valor) -> None:
        numero = converter_decimal(valor, "saldo")
        if numero < 0:
            raise ValueError("O saldo não pode ser negativo.")
        self._saldo = numero

    @property
    def transacoes(self) -> tuple:
        """Retorna o histórico sem expor a lista interna."""
        return tuple(self._transacoes)

    def depositar(self, valor) -> None:
        """Adiciona dinheiro à conta e registra a operação."""
        quantia = converter_decimal(valor)
        if quantia <= 0:
            raise ValueError("O depósito deve ser maior que zero.")
        self.saldo += quantia
        self._registrar_transacao("DEPOSITO", quantia, "Depósito em conta")

    def sacar(self, valor) -> None:
        """Retira dinheiro da conta, respeitando as regras da modalidade."""
        quantia = converter_decimal(valor)
        if quantia <= 0:
            raise ValueError("O saque deve ser maior que zero.")
        if quantia > self.saldo:
            raise ValueError("Saldo insuficiente.")
        self.saldo -= quantia
        self._registrar_transacao("SAQUE", quantia, "Saque em conta")

    def _registrar_transacao(self, tipo: str, valor, descricao: str) -> None:
        """Cria e armazena uma transação no histórico da conta."""
        self._transacoes.append(Transacao(tipo, valor, descricao))

    @abstractmethod
    def aplicar_rendimento(self) -> Decimal:
        """Aplica o rendimento específico da modalidade de conta."""
        raise NotImplementedError

    def __str__(self) -> str:
        return (
            f"{self.__class__.__name__} Nº {self.numero} | "
            f"Titular: {self.titular.nome} | Saldo: R$ {self.saldo:.2f}"
        )

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}(numero={self.numero!r}, "
            f"titular={self.titular!r}, saldo_inicial={str(self.saldo)!r})"
        )

    def __eq__(self, outro) -> bool:
        if not isinstance(outro, Conta):
            return NotImplemented
        return self.numero == outro.numero

    def __lt__(self, outra) -> bool:
        if not isinstance(outra, Conta):
            return NotImplemented
        return self.saldo < outra.saldo


class ContaCorrente(Conta):
    """Conta corrente sem rendimento automático."""

    def __init__(self, numero: str, titular: Cliente, saldo_inicial=0, limite=500):
        super().__init__(numero, titular, saldo_inicial)
        self.limite = limite
        self._limite_utilizado = Decimal("0.00")

    @property
    def limite_utilizado(self) -> Decimal:
        """Retorna a parte do limite que já foi utilizada."""
        return self._limite_utilizado

    @property
    def limite(self) -> Decimal:
        """Retorna o limite adicional disponível."""
        return self._limite

    @limite.setter
    def limite(self, valor) -> None:
        numero = converter_decimal(valor, "limite")
        if numero < 0:
            raise ValueError("O limite não pode ser negativo.")
        self._limite = numero

    def depositar(self, valor) -> None:
        """Deposita dinheiro e primeiro recompõe eventual limite utilizado."""
        quantia = converter_decimal(valor)
        if quantia <= 0:
            raise ValueError("O depósito deve ser maior que zero.")

        pagamento_limite = min(quantia, self.limite_utilizado)
        self._limite_utilizado -= pagamento_limite
        restante = quantia - pagamento_limite
        if restante > 0:
            self.saldo += restante
        self._registrar_transacao("DEPOSITO", quantia, "Depósito em conta corrente")

    def sacar(self, valor) -> None:
        """Realiza saque considerando o limite disponível da conta corrente."""
        quantia = converter_decimal(valor)
        if quantia <= 0:
            raise ValueError("O saque deve ser maior que zero.")

        disponivel = self.saldo + self.limite - self.limite_utilizado
        if quantia > disponivel:
            raise ValueError("Saldo e limite insuficientes.")

        parte_do_saldo = min(quantia, self.saldo)
        self.saldo -= parte_do_saldo
        self._limite_utilizado += quantia - parte_do_saldo
        self._registrar_transacao("SAQUE", quantia, "Saque em conta corrente")

    def aplicar_rendimento(self) -> Decimal:
        """Conta corrente não recebe rendimento automático."""
        return Decimal("0.00")

    def __str__(self) -> str:
        return (
            f"{super().__str__()} | Limite: R$ {self.limite:.2f} | "
            f"Limite utilizado: R$ {self.limite_utilizado:.2f}"
        )

    def __repr__(self) -> str:
        return (
            f"ContaCorrente(numero={self.numero!r}, titular={self.titular!r}, "
            f"saldo={str(self.saldo)!r}, limite={str(self.limite)!r}, "
            f"limite_utilizado={str(self.limite_utilizado)!r})"
        )


class ContaPoupanca(Conta):
    """Conta poupança que recebe rendimento percentual."""

    def __init__(self, numero: str, titular: Cliente, saldo_inicial=0, taxa_rendimento=0.005):
        super().__init__(numero, titular, saldo_inicial)
        self.taxa_rendimento = taxa_rendimento

    @property
    def taxa_rendimento(self) -> Decimal:
        """Retorna a taxa de rendimento em formato decimal."""
        return self._taxa_rendimento

    @taxa_rendimento.setter
    def taxa_rendimento(self, valor) -> None:
        taxa = converter_decimal(valor, "taxa de rendimento")
        if taxa < 0 or taxa > 1:
            raise ValueError("A taxa deve estar entre 0 e 1 (0% a 100%).")
        self._taxa_rendimento = taxa

    def aplicar_rendimento(self) -> Decimal:
        """Calcula e adiciona o rendimento ao saldo da poupança."""
        rendimento = (self.saldo * self.taxa_rendimento).quantize(Decimal("0.01"))
        if rendimento > 0:
            self.saldo += rendimento
            self._registrar_transacao(
                "RENDIMENTO", rendimento, "Rendimento da conta poupança"
            )
        return rendimento

    def __str__(self) -> str:
        percentual = self.taxa_rendimento * 100
        return f"{super().__str__()} | Rendimento: {percentual:.2f}%"

    def __repr__(self) -> str:
        return (
            f"ContaPoupanca(numero={self.numero!r}, titular={self.titular!r}, "
            f"saldo={str(self.saldo)!r}, taxa_rendimento={str(self.taxa_rendimento)!r})"
        )


class Banco:
    """Gerencia clientes e contas bancárias."""

    def __init__(self, nome: str):
        self.nome = nome
        self._clientes: List[Cliente] = []
        self._contas: List[Conta] = []
        self._proximo_numero = 1

    @property
    def nome(self) -> str:
        """Retorna o nome do banco."""
        return self._nome

    @nome.setter
    def nome(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O nome do banco não pode ser vazio.")
        self._nome = valor.strip()

    @property
    def clientes(self) -> tuple:
        """Retorna os clientes cadastrados."""
        return tuple(self._clientes)

    @property
    def contas(self) -> tuple:
        """Retorna as contas cadastradas."""
        return tuple(self._contas)

    def cadastrar_cliente(self, cliente: Cliente) -> None:
        """Cadastra um cliente, impedindo CPF duplicado."""
        if not isinstance(cliente, Cliente):
            raise TypeError("É necessário informar um objeto Cliente.")
        if cliente in self._clientes:
            raise ValueError("Já existe um cliente cadastrado com esse CPF.")
        self._clientes.append(cliente)

    def _gerar_numero_conta(self) -> str:
        """Gera um número sequencial para a nova conta."""
        numero = f"{self._proximo_numero:04d}"
        self._proximo_numero += 1
        return numero

    def _validar_cliente_cadastrado(self, cliente: Cliente) -> None:
        if cliente not in self._clientes:
            raise ValueError("Cadastre o cliente antes de abrir uma conta.")

    def abrir_conta_corrente(
        self, cliente: Cliente, saldo_inicial=0, limite=500
    ) -> ContaCorrente:
        """Abre uma conta corrente para um cliente cadastrado."""
        self._validar_cliente_cadastrado(cliente)
        conta = ContaCorrente(
            self._gerar_numero_conta(), cliente, saldo_inicial, limite
        )
        self._contas.append(conta)
        cliente.adicionar_conta(conta)
        return conta

    def abrir_conta_poupanca(
        self, cliente: Cliente, saldo_inicial=0, taxa_rendimento=0.005
    ) -> ContaPoupanca:
        """Abre uma conta poupança para um cliente cadastrado."""
        self._validar_cliente_cadastrado(cliente)
        conta = ContaPoupanca(
            self._gerar_numero_conta(), cliente, saldo_inicial, taxa_rendimento
        )
        self._contas.append(conta)
        cliente.adicionar_conta(conta)
        return conta

    def buscar_conta(self, numero: str) -> Optional[Conta]:
        """Localiza uma conta pelo número."""
        for conta in self._contas:
            if conta.numero == str(numero):
                return conta
        return None

    def __str__(self) -> str:
        return (
            f"Banco {self.nome} | Clientes: {len(self._clientes)} | "
            f"Contas: {len(self._contas)}"
        )

    def __repr__(self) -> str:
        return f"Banco(nome={self.nome!r})"


def demonstrar_sistema() -> None:
    """Cria dados de exemplo e demonstra os requisitos do desafio."""
    banco = Banco("Banco Sprint")

    # Três clientes.
    ana = Cliente("Ana Souza", "123.456.789-01")
    bruno = Cliente("Bruno Lima", "234.567.890-12")
    carla = Cliente("Carla Santos", "345.678.901-23")

    for cliente in (ana, bruno, carla):
        banco.cadastrar_cliente(cliente)

    # Quatro contas, de duas classes diferentes.
    conta_ana = banco.abrir_conta_corrente(ana, 1200, 300)
    poupanca_ana = banco.abrir_conta_poupanca(ana, 2500, 0.01)
    conta_bruno = banco.abrir_conta_corrente(bruno, 800, 500)
    poupanca_carla = banco.abrir_conta_poupanca(carla, 1800, 0.008)

    # Movimentações geram instâncias de Transacao.
    conta_ana.depositar(200)
    conta_bruno.sacar(100)
    poupanca_ana.depositar(150)
    poupanca_carla.aplicar_rendimento()

    print("=" * 65)
    print(banco)
    print("\nCLIENTES")
    for cliente in banco.clientes:
        print(cliente)

    print("\nPOLIMORFISMO: mesmo método, comportamentos diferentes")
    contas: List[Conta] = [conta_ana, poupanca_ana, conta_bruno, poupanca_carla]
    for conta in contas:
        rendimento = conta.aplicar_rendimento()
        print(f"{conta.numero} ({type(conta).__name__}): rendimento de R$ {rendimento:.2f}")

    print("\nCONTAS ORDENADAS POR SALDO (uso de __lt__)")
    for conta in sorted(contas):
        print(conta)

    print("\nHISTÓRICO DE UMA CONTA")
    for transacao in poupanca_ana.transacoes:
        print(transacao)

    print("\nREPRESENTAÇÃO TÉCNICA (__repr__)")
    print(repr(conta_ana))

    print("\nTOTAL DE OBJETOS CRIADOS")
    total_transacoes = sum(len(conta.transacoes) for conta in contas)
    total_objetos = len(banco.clientes) + len(contas) + total_transacoes + 1
    print(
        f"{len(banco.clientes)} clientes + {len(contas)} contas + "
        f"{total_transacoes} transações + 1 banco = {total_objetos} objetos"
    )

    print("=" * 65)


if __name__ == "__main__":
    try:
        demonstrar_sistema()
    except (ValueError, TypeError) as erro:
        print(f"Erro na operação: {erro}")
