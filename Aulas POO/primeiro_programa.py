
class Bicicleta:
    def __init__(self, valor, modelo, ano, cor):
        self.valor = valor
        self.modelo = modelo
        self.ano = ano
        self.cor = cor
    
    def buzinar(self):
        print("Plim Plim...")
    
    def parar(self):
        print("Parando a bicicleta...")
        print("Bicicleta parada.")

    def correr(self):
        print("A bicicleta está correndo...")



b1 = Bicicleta(600, "caloi", 2020, "vermelha")

b1.buzinar()
b1.correr()
b1.parar()
