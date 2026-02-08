import textwrap
from datetime import datetime
from abc import ABC, abstractmethod
from functools import wraps


# ==============================
# DECORATOR LOG
# ==============================

def log_transacao(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        data_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[LOG] {data_hora} | Transação: {func.__name__}")
        return func(*args, **kwargs)
    return wrapper


# ==============================
# INTERFACE TRANSACAO
# ==============================

class Transacao(ABC):

    @abstractmethod
    def registrar(self, conta):
        pass


# ==============================
# HISTORICO
# ==============================

class Historico:
    def __init__(self):
        self.transacoes = []

    def adicionar_transacao(self, transacao):
        self.transacoes.append({
            "tipo": transacao.__class__.__name__,
            "valor": transacao.valor,
            "data": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        })


# ==============================
# CONTA
# ==============================

class Conta:
    def __init__(self, numero, cliente, agencia="0001"):
        self.saldo = 0.0
        self.numero = numero
        self.agencia = agencia
        self.cliente = cliente
        self.historico = Historico()

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            return True
        print("Valor inválido para depósito.")
        return False

    def sacar(self, valor):
        if valor > self.saldo:
            print("Saldo insuficiente.")
            return False

        if valor <= 0:
            print("Valor inválido.")
            return False

        self.saldo -= valor
        return True

    @classmethod
    def nova_conta(cls, cliente, numero):
        return cls(numero, cliente)


# ==============================
# CONTA CORRENTE
# ==============================

class ContaCorrente(Conta):
    def __init__(self, numero, cliente, limite=500, limite_saques=3):
        super().__init__(numero, cliente)
        self.limite = limite
        self.limite_saques = limite_saques
        self.saques_realizados = 0

    def sacar(self, valor):
        if self.saques_realizados >= self.limite_saques:
            print("Limite de saques excedido.")
            return False

        if valor > self.limite:
            print("Valor excede o limite por saque.")
            return False

        if super().sacar(valor):
            self.saques_realizados += 1
            return True

        return False


# ==============================
# CLIENTE
# ==============================

class Cliente:
    def __init__(self, endereco):
        self.endereco = endereco
        self.contas = []

    def realizar_transacao(self, conta, transacao):
        transacao.registrar(conta)

    def adicionar_conta(self, conta):
        self.contas.append(conta)


# ==============================
# PESSOA FISICA
# ==============================

class PessoaFisica(Cliente):
    def __init__(self, nome, cpf, data_nascimento, endereco):
        super().__init__(endereco)
        self.nome = nome
        self.cpf = cpf
        self.data_nascimento = data_nascimento


# ==============================
# DEPOSITO
# ==============================

class Deposito(Transacao):
    def __init__(self, valor):
        self.valor = valor

    @log_transacao
    def registrar(self, conta):
        if conta.depositar(self.valor):
            conta.historico.adicionar_transacao(self)


# ==============================
# SAQUE
# ==============================

class Saque(Transacao):
    def __init__(self, valor):
        self.valor = valor

    @log_transacao
    def registrar(self, conta):
        if conta.sacar(self.valor):
            conta.historico.adicionar_transacao(self)


# ==============================
# FUNCOES AUXILIARES
# ==============================

def menu():
    menu = """
    ========== MENU ==========
    [u] Criar Usuário
    [c] Criar Conta Corrente
    [l] Listar Contas
    [d] Depositar
    [s] Sacar
    [e] Extrato
    [q] Sair
    => """
    return input(textwrap.dedent(menu))


def filtrar_usuario(cpf, usuarios):
    for usuario in usuarios:
        if usuario.cpf == cpf:
            return usuario
    return None


def selecionar_conta(cliente):
    if not cliente.contas:
        print("Cliente não possui contas.")
        return None
    return cliente.contas[0]  # simplificado (1 conta)


# ==============================
# MAIN
# ==============================

def main():
    usuarios = []
    numero_conta = 1

    while True:
        opcao = menu()

        # ======================
        # CRIAR USUARIO
        # ======================
        if opcao == "u":
            nome = input("Nome: ")
            cpf = input("CPF: ")
            data = input("Data nascimento: ")
            endereco = input("Endereço: ")

            if filtrar_usuario(cpf, usuarios):
                print("Usuário já existe.")
                continue

            usuario = PessoaFisica(nome, cpf, data, endereco)
            usuarios.append(usuario)

            print("Usuário criado.")

        # ======================
        # CRIAR CONTA
        # ======================
        elif opcao == "c":
            cpf = input("CPF do cliente: ")
            cliente = filtrar_usuario(cpf, usuarios)

            if not cliente:
                print("Cliente não encontrado.")
                continue

            conta = ContaCorrente.nova_conta(cliente, numero_conta)
            cliente.adicionar_conta(conta)

            print("Conta criada.")
            numero_conta += 1

        # ======================
        # LISTAR CONTAS
        # ======================
        elif opcao == "l":
            for usuario in usuarios:
                for conta in usuario.contas:
                    print(
                        f"Agência: {conta.agencia} | "
                        f"Conta: {conta.numero} | "
                        f"Titular: {usuario.nome} | "
                        f"Saldo: R$ {conta.saldo:.2f}"
                    )

        # ======================
        # DEPOSITO
        # ======================
        elif opcao == "d":
            cpf = input("CPF: ")
            cliente = filtrar_usuario(cpf, usuarios)
            if not cliente:
                print("Cliente não encontrado.")
                continue

            conta = selecionar_conta(cliente)
            valor = float(input("Valor depósito: "))

            transacao = Deposito(valor)
            cliente.realizar_transacao(conta, transacao)

        # ======================
        # SAQUE
        # ======================
        elif opcao == "s":
            cpf = input("CPF: ")
            cliente = filtrar_usuario(cpf, usuarios)
            if not cliente:
                print("Cliente não encontrado.")
                continue

            conta = selecionar_conta(cliente)
            valor = float(input("Valor saque: "))

            transacao = Saque(valor)
            cliente.realizar_transacao(conta, transacao)

        # ======================
        # EXTRATO
        # ======================
        elif opcao == "e":
            cpf = input("CPF: ")
            cliente = filtrar_usuario(cpf, usuarios)
            conta = selecionar_conta(cliente)

            print("\n====== EXTRATO ======")
            for t in conta.historico.transacoes:
                print(f"{t['tipo']} - R$ {t['valor']:.2f} - {t['data']}")

            print(f"\nSaldo: R$ {conta.saldo:.2f}")
            print("=====================")

        # ======================
        # SAIR
        # ======================
        elif opcao == "q":
            break

        else:
            print("Opção inválida.")


# ==============================
# START
# ==============================

if __name__ == "__main__":
    main()
