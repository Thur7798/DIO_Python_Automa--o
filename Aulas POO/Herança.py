class Veiculo:
    def __init__(self, marca, modelo, ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
    
    def exibir_informacoes(self):
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Ano: {self.ano}")
    pass

class Carro(Veiculo):
    def __init__(self, marca, modelo, ano, numero_portas):
        super().__init__(marca, modelo, ano)
        self.numero_portas = numero_portas
    
    def exibir_informacoes(self):
        super().exibir_informacoes()
        print(f"Número de Portas: {self.numero_portas}")
    pass

class Motocicleta(Veiculo):
    def __init__(self, marca, modelo, ano, tipo):
        super().__init__(marca, modelo, ano)
        self.tipo = tipo
    
    def exibir_informacoes(self):
        super().exibir_informacoes()
        print(f"Tipo: {self.tipo}")
    pass    

class Caminhão(Veiculo):
    def __init__(self, marca, modelo, ano, capacidade_carga):
        super().__init__(marca, modelo, ano)
        self.capacidade_carga = capacidade_carga
    
    def exibir_informacoes(self):
        super().exibir_informacoes()
        print(f"Capacidade de Carga: {self.capacidade_carga} kg")
    pass    

moto = Motocicleta("Honda", "CB500", 2020, "Esportiva")
moto.exibir_informacoes()

carro = Carro("Toyota", "Corolla", 2021, 4)
carro.exibir_informacoes()

caminhao = Caminhão("Volvo", "FH16", 2019, 25000)
caminhao.exibir_informacoes()
