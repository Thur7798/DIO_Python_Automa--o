class Cachorro:
    def __init__(self, nome, cor, acordado=True):
        self.nome = nome
        self.cor = cor
        self.acordado = acordado
    
    def __del__(self):
        print(f"O cachorro {self.nome} foi deletado.")

c1 = Cachorro("Rex", "preto")