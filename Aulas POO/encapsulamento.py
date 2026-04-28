class Conta:
    def __init__(self, nroAgencia, saldo=0):
        self.__saldo = saldo  # Atributo privado
        self.nroAgencia = nroAgencia

    def depositar(self, valor):
        self.__saldo += valor

    def sacar(self, valor):
        if valor <= self.__saldo:
            self.__saldo -= valor
        else:
            print("Saldo insuficiente")

    def mostrar_saldo(self):
        print(f"Saldo atual: {self.__saldo}")

conta = Conta(1234, 100)
#print(conta._saldo)  # Isso causará um erro, pois __saldo é privado

conta.depositar(100)
conta.mostrar_saldo()  # Saldo atual: 200
print(conta.nroAgencia)  # Acessando o atributo público nroAgencia




class FOO:
    def __init__(self, x=None):
        self.__x = x  # Atributo privado

    @property
    def x(self):
        return self.__x or 0
    
    @x.setter
    def x(self, value):
        __x = self.__x or 0
        __value = value or 0
        self.__x = __x + __value
    @x.deleter
    def x(self):
        self.__x = -1

foo = FOO(10)
print(foo.x)  # Acessando o valor de x usando o getter
foo.x = 20  # Modificando o valor de x usando o setter
print(foo.x)  # Acessando o valor de x novamente para verificar a modificação
del foo.x  # Deletando o valor de x usando o deleter
print(foo.x)  # Acessando o valor de x após deletar para verificar o

