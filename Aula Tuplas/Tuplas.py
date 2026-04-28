frutas = ("maçã", "banana", "laranja", "uva")
letra = tuple("python")
numeros = ([1, 2, 3, 4])

pais = ("Brasil", )

frutas[0] # Acessar o primeiro elemento da tupla frutas
letra[1] # Acessar o segundo elemento da tupla letra

frutas[-1] # Acessar o último elemento da tupla frutas
letra[-2] # Acessar o penúltimo elemento da tupla letra

matriz =(
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9)
)

matriz[0] # Acessar a primeira linha da matriz
matriz[0][0] # Acessar o primeiro elemento da primeira linha da matriz
matriz [0][-1] # Acessar o último elemento da primeira linha da matriz

frutas[2:] # Acessar os elementos a partir do índice 2 da tupla frutas
frutas[:2] # Acessar os elementos até o índice 2 da tupla frutas
frutas[1:3] # Acessar os elementos do índice 1 até o índice 3 da tupla frutas
frutas[0:3:2] # Acessar os elementos do índice 0 até o índice 3, pulando de 2 em 2 da tupla frutas
frutas[::] # Acessar todos os elementos da tupla frutas
frutas[::-1] # Acessar todos os elementos da tupla frutas em ordem reversa

carros = ("Fusca", "Gol", "Palio", "Corsa")

for indice, carro in enumerate(carros):
    print(f"Índice: {indice}, Carro: {carro}")

cores = ("vermelho", "verde", "azul")
cores.count("verde") # Contar quantas vezes a cor "verde" aparece na tupla cores

cores.index("azul") # Obter o índice da cor "azul" na tupla cores

len(cores) # Obter o número de elementos na tupla cores