class Pessoa:
    def __init__(self, nomeDigitado, idadeDigitada):
        self.nome = nomeDigitado
        self.idade = idadeDigitada

    def apresentar(self):
        print(f'Olá, meu nome é {self.nome} | Idade: {self.idade}')

    def fazerAniversario(self):
        self.idade += 1
        # self.idade = self.idade + 1

    def verificarIdade(self):
        if self.idade < 18:
            print('Menor de idade')
        else:
            print('Maior de idade')

pessoa1 = Pessoa('Samuel', 22)
pessoa1.apresentar()
pessoa1.fazerAniversario()
pessoa1.apresentar()
pessoa1.verificarIdade()

pessoa2 = Pessoa('Luiz', 39)
pessoa2.apresentar()
pessoa2.fazerAniversario()
pessoa2.apresentar()