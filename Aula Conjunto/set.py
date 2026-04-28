set([1, 2, 3, 1, 3, 4]) #{1, 2, 3, 4}
set("Abacaxi") #{'a', 'b', 'c', 'x', 'i'}
set(("palio", "gol", "celta", "palio")) #{'palio', 'gol', 'celta'}

numeros = {1, 2, 3, 4, 5}
numeros = list(numeros)
print(numeros[0]) #1

carros = {"palio", "gol", "celta"}

for indice, carro in enumerate(carros):
    print(f"{indice} : {carro}")

conjunto_a = {1, 2, 3, 4, 5}
conjunto_b = {4, 5, 6, 7, 8}

conjunto_a.union(conjunto_b) #{1, 2, 3, 4, 5, 6, 7, 8}
conjunto_a.intersection(conjunto_b) #{4, 5}

conjunto_a.difference(conjunto_b) #{1, 2, 3}
conjunto_b.difference(conjunto_a) #{6, 7, 8}

conjunto_a.symmetric_difference(conjunto_b) #{1, 2, 3, 6, 7, 8}

conjunto_a.issubset(conjunto_b) #False
conjunto_a.issuperset(conjunto_b) #False

sorteio = {1, 23}

sorteio.add(45)
sorteio.add(23) #Não adiciona, pois o 23 já existe
print(sorteio) #{1, 23, 45}

sorteio.clear()
