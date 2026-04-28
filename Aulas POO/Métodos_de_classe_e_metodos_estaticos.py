class Pessoa:
    def __init__(self, nome = None, idade = None):
        self.nome = nome
        self.idade = idade

    @classmethod
    def criar_pessoa(cls, nome, idade):
        return cls(nome, idade)

    @staticmethod  
    def e_maior_de_idade(idade):
        return idade >= 18
    
    def __str__(self):
        return f"Nome: {self.nome}, Idade: {self.idade}"
    

pessoa1 = Pessoa.criar_pessoa("João", 30)
print(pessoa1)


print(Pessoa.e_maior_de_idade(20))  # True
print(Pessoa.e_maior_de_idade(15))  # False
        