class Estudante:
    escola = "DIO"

    def __init__(self, nome, matricula):
        self.nome = nome
        self.matricula = matricula
    
    def __str__(self) -> str:
        return f"Nome: {self.nome}, Matrícula: {self.matricula}, Escola: {Estudante.escola}"

estudante1 = Estudante("João", 123)
estudante2 = Estudante("Maria", 456)
print(estudante1)  # Nome: João, Matrícula: 123, Escola: DIO
print(estudante2)  # Nome: Maria, Matrícula: 456, Escola
Estudante.escola = "DIO - Digital Innovation One"
estudante3 = Estudante("Pedro", 789)
print(estudante1)
print(estudante2)
print(estudante3)  # Nome: Pedro, Matrícula: 789, Escola
        