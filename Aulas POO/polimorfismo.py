class Passaro:
    def voar(self): pass

class Pardal(Passaro):
    def voar(self):
        print("O pardal está voando")

class Avestruz(Passaro):
    def voar(self):
        print("O avestruz não pode voar")

def plano_de_voo(passaro):
    passaro.voar()

plano_de_voo(Pardal())  # O pardal está voando
plano_de_voo(Avestruz())  # O avestruz não pode voar
