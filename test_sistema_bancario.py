import unittest

from sist_bancario_POO import (
    PessoaFisica,
    ContaCorrente,
    Deposito,
    Saque
)


class TestFluxoCompletoBancario(unittest.TestCase):

    # ==========================================
    # SETUP → executa antes de cada teste
    # ==========================================
    def setUp(self):

        # Criando usuário
        self.cliente = PessoaFisica(
            nome="José Teste",
            cpf="12345678900",
            data_nascimento="01-01-2000",
            endereco="Rua Teste, 123"
        )

        # Criando conta corrente
        self.conta = ContaCorrente.nova_conta(
            cliente=self.cliente,
            numero=1
        )

        self.cliente.adicionar_conta(self.conta)

    # ==========================================
    # TESTE CRIAÇÃO USUÁRIO
    # ==========================================
    def test_criacao_usuario(self):

        self.assertEqual(self.cliente.nome, "José Teste")
        self.assertEqual(self.cliente.cpf, "12345678900")
        self.assertEqual(len(self.cliente.contas), 1)

    # ==========================================
    # TESTE CRIAÇÃO CONTA
    # ==========================================
    def test_criacao_conta_corrente(self):

        self.assertEqual(self.conta.numero, 1)
        self.assertEqual(self.conta.agencia, "0001")
        self.assertEqual(self.conta.saldo, 0)

    # ==========================================
    # TESTE DEPÓSITO + SALDO
    # ==========================================
    def test_deposito_atualiza_saldo(self):

        deposito = Deposito(1000)
        self.cliente.realizar_transacao(self.conta, deposito)

        self.assertEqual(self.conta.saldo, 1000)

    # ==========================================
    # TESTE SAQUE + SALDO
    # ==========================================
    def test_saque_atualiza_saldo(self):

        Deposito(1000).registrar(self.conta)
        Saque(250).registrar(self.conta)

        self.assertEqual(self.conta.saldo, 750)

    # ==========================================
    # TESTE FLUXO COMPLETO
    # ==========================================
    def test_fluxo_completo(self):

        # Depósitos
        Deposito(1000).registrar(self.conta)
        Deposito(500).registrar(self.conta)

        # Saques
        Saque(200).registrar(self.conta)
        Saque(100).registrar(self.conta)

        # Saldo esperado
        saldo_esperado = 1200

        self.assertEqual(self.conta.saldo, saldo_esperado)

    # ==========================================
    # TESTE HISTÓRICO COMPLETO
    # ==========================================
    def test_historico_transacoes(self):

        Deposito(100).registrar(self.conta)
        Saque(50).registrar(self.conta)

        historico = self.conta.historico.transacoes

        self.assertEqual(len(historico), 2)
        self.assertEqual(historico[0]["tipo"], "Deposito")
        self.assertEqual(historico[1]["tipo"], "Saque")

    # ==========================================
    # TESTE LIMITE SAQUES
    # ==========================================
    def test_limite_saques(self):

        Deposito(1000).registrar(self.conta)

        for _ in range(3):
            Saque(100).registrar(self.conta)

        # 4º saque não deve registrar
        Saque(100).registrar(self.conta)

        self.assertEqual(self.conta.saques_realizados, 3)

    # ==========================================
    # TESTE SAQUE SEM SALDO
    # ==========================================
    def test_saque_sem_saldo(self):

        Saque(100).registrar(self.conta)

        self.assertEqual(self.conta.saldo, 0)



# ==========================================
# EXECUÇÃO
# ==========================================
if __name__ == "__main__":
    unittest.main()
