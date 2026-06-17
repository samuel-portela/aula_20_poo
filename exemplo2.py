class Carro:
    def __init__(self, marcaDigitada, modeloDigitado, velocidadeDigitada):
        self.marca = marcaDigitada
        self.modelo = modeloDigitado
        self.velocidade = velocidadeDigitada

    def acelerar(self):
        self.velocidade += 10

    def frear(self):
        self.velocidade = 0

    def exibirVelocidade(self):
        print(f'Velocidade atual {self.velocidade} Km/h')

celta = Carro('Chevrolet', 'Celta', 100)
celta.exibirVelocidade()
celta.acelerar()
celta.exibirVelocidade()
celta.frear()
celta.exibirVelocidade()