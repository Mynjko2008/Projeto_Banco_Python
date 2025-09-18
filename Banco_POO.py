import datetime
import random

class ContaBancaria:
    def __init__(self, numero_conta, titular, saldo_inicial=0.0):
        self._numero_conta = numero_conta
        self._titular = titular
        self._saldo = saldo_inicial
        self._transacoes = []
        self._registrar_transacao("Abertura de Conta", saldo_inicial)

    def _registrar_transacao(self, tipo, valor):
        self._transacoes.append({
            "Data": datetime.datetime.now(),
            "Tipo": tipo,
            "Valor": valor,
            "Saldo": self._saldo
        })

    def depositar(self, valor):
        self._saldo += valor
        self._registrar_transacao("Depósito", valor)

    def sacar(self, valor):
        if self._saldo >= valor:
            self._saldo -= valor
            self._registrar_transacao("Saque", valor)

    def transferir(self, conta_destino, valor):
        if self._saldo >= valor:
            self._saldo -= valor
            conta_destino.depositar(valor)
            self._registrar_transacao("Transferência", valor)

    def consultar_saldo(self):
        return self._saldo

    def exibir_extrato(self):
        print(f"\nExtrato de {self._titular} ({self._numero_conta}):")
        for t in self._transacoes:
            print(f"{t['Data']} | {t['Tipo']} | R${t['Valor']:.2f} | Saldo: R${t['Saldo']:.2f}")

    def calcular_tarifa(self):
        return 0.0


class CalculadoraTarifas:
    @staticmethod
    def tarifa_base():
        return 5.0

    @staticmethod
    def tarifa_transacao(num):
        return max(0, (num - 10) * 1.5)

    @staticmethod
    def tarifa_saldo(saldo):
        return 10.0 if saldo < 1000 else 0.0


class ContaCorrente(ContaBancaria):
    def __init__(self, numero_conta, titular, saldo_inicial=0.0, limite=500.0):
        super().__init__(numero_conta, titular, saldo_inicial)
        self._limite = limite

    def sacar(self, valor):
        if self._saldo + self._limite >= valor:
            self._saldo -= valor
            self._registrar_transacao("Saque", valor)

    def calcular_tarifa(self):
        return (CalculadoraTarifas.tarifa_base() +
                CalculadoraTarifas.tarifa_transacao(len(self._transacoes)) +
                CalculadoraTarifas.tarifa_saldo(self._saldo))


class ContaPoupanca(ContaBancaria):
    def __init__(self, numero_conta, titular, saldo_inicial=0.0, juros=0.5):
        super().__init__(numero_conta, titular, saldo_inicial)
        self._juros = juros

    def aplicar_juros(self):
        ganho = self._saldo * (self._juros / 100)
        self._saldo += ganho
        self._registrar_transacao("Juros", ganho)

    def calcular_tarifa(self):
        return CalculadoraTarifas.tarifa_base() * 0.5 + CalculadoraTarifas.tarifa_saldo(self._saldo)


class ContaUniversitaria(ContaBancaria):
    def __init__(self, numero_conta, titular, saldo_inicial=0.0, limite_op=2000.0):
        super().__init__(numero_conta, titular, saldo_inicial)
        self._limite_op = limite_op

    def sacar(self, valor):
        if valor <= self._limite_op and self._saldo >= valor:
            super().sacar(valor)

    def transferir(self, conta_destino, valor):
        if valor <= self._limite_op and self._saldo >= valor:
            super().transferir(conta_destino, valor)

    def calcular_tarifa(self):
        return 0.0

    
if __name__ == "__main__":
    # Saldos iniciais aleatórios entre 500 e 5000
    c1 = ContaCorrente("123", "João", random.randint(500, 5000))
    c2 = ContaPoupanca("456", "Maria", random.randint(500, 5000))
    c3 = ContaUniversitaria("789", "Pedro", random.randint(500, 5000))

    # Operações aleatórias
    c1.depositar(random.randint(100, 1000))
    c1.sacar(random.randint(50, 500))
    c1.transferir(c3, random.randint(50, 500))

    c2.aplicar_juros()
    c2.sacar(random.randint(50, 800))

    c3.sacar(random.randint(50, 300))
    c3.depositar(random.randint(100, 700))

    # Extratos
    c1.exibir_extrato()
    c2.exibir_extrato()
    c3.exibir_extrato()