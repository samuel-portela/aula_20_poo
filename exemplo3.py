class ContaBancaria:
    def __init__(self, titularDigitado, saldoDigitado):
        self.titular = titularDigitado
        self.saldo = saldoDigitado

    def depositar(self, valorDigitado):
        self.saldo += valorDigitado
    
    def sacar(self, valorDigitado):
        if valorDigitado > self.saldo:
            print('Você não pode sacar esse valor!')
        else:
            self.saldo -= valorDigitado

    def exibirSaldo(self):
        print(f'O valor em conta é {self.saldo}')

conta = ContaBancaria('Luiz', 10000)
conta.exibirSaldo()
conta.depositar(5000)
conta.exibirSaldo()
conta.sacar(1000)
conta.exibirSaldo()