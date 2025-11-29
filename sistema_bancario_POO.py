from abc import ABC, abstractmethod
from datetime import datetime

class Historico:
    def __init__(self):
        self.transacoes = []

    def adicionar_transacao(self, transacao):
        self.transacoes.append(transacao)

class Transacao(ABC):

    @abstractmethod
    def registar(self, conta):
        pass

class Deposito(Transacao):
    def __init__(self, valor):
       self.valor = valor
    
    def registar(self, conta):
        if self.valor <= 0:
            raise ValueError("o valor do depósito deve ser maior que zero")

        saldo += self.valor
        conta.Historico.adicionar_transacao(self)

class Saque(Transacao):
    def __init__(self, valor):
        self.valor = valor

    def regisar(self,conta):
        if self.valor <=0 :
            raise ValueError("O valor de saque deve ser maior que zero")
        
        if conta.saldo < self.valor:
            raise ValueError("Saldo Insuficiente!")
        
        saldo -= self.valor
        conta.Historico.adicionar_transacao(self)

class Conta:
    def __init__(self, num_agencia, num_conta, cliente):
        self.num_agencia = num_agencia
        self.num_conta = num_conta
        self.cliente = cliente
        self.saldo = 0.0
        self.historico = Historico()
    
    @classmethod
    def nova_conta(cls, cliente, num_conta):
        conta = cls("0001", num_conta, cliente)
        cliente.adicionar_conta(conta)
        return conta
    
    def sacar(self, transacao):
        transacao.registrar(self)

    def depositar(self, transacao):
        transacao.registar(self)

class Cliente:
    def __init__(self, nome, cpf, data_nascimento, endereco):
        self.nome = nome
        self.cpf = cpf
        self.data_nascimento = data_nascimento
        self.endereco = endereco

    def adicionar_conta(self, conta):
        self.contas.apeend(conta)

    def listar_conta(self):
        return self.contas
    
    def __str__(self):
        return f"Cliente: {self.nome} - CPF: {self.cpf}"
    
class ContaCorrente(Conta):
    def __init__(self, numero, cliente, limite=500, limite_saques=3):
        super().__init__(numero, cliente)
        self.limite = limite
        self.limite_saques = limite_saques
        self.numero_saques = 0

    def sacar(self, saque):
        """Regra específica da ContaCorrente."""
        valor = saque.valor
        
        # 1. Valor inválido
        if valor <= 0:
            return False

        # 2. Verifica limite de saques
        if self.numero_saques >= self.limite_saques:
            print("Limite diário de saques atingido.")
            return False

        # 3. Verifica limite financeiro (saldo + limite)
        if valor > (self.saldo + self.limite):
            print("Valor excede saldo + limite disponível.")
            return False

        # 4. Saque permitido
        self.saldo -= valor
        self.historico.append(saque)
        self.numero_saques += 1
        return True
