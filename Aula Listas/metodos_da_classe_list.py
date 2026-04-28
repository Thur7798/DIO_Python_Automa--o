lista = []
lista.append(1)
lista.append("Python")
lista.append([40, 30, 20])
print(lista)

l1=lista.copy()

lista.clear()
print(lista) 

print(l1)

cores = ["vermelho", "verde", "azul", "amarelo", "roxo"]
cores.count("verde") # conta quantas vezes o elemento aparece na lista
cores.count("azul")
cores.count("vermelho")

linguagens = ["C++", "Python", "JavaScript"]
print(linguagens)

linguagens.extend(["Java", "C#"]) # adiciona os elementos de outra lista
print(linguagens)

linguagens.index("Python") # retorna o índice do elemento
linguagens.index("JavaScript")

linguagens.pop() # C#
linguagens.pop() # Java
linguagens.pop(0) # C++

linguagens = ["python", "js", "c", "java", "csharp"]
linguagens.remove("c") # remove o elemento da lista
print(linguagens)

linguagens.append("c")

linguagens.sort() # ordena a lista em ordem alfabética
linguagens.sort(reverse=True) # ordena a lista em ordem alfabética inversa
linguagens.sort(key=lambda x: len(x)) # ordena a lista pelo tamanho das strings
linguagens.sort(key=lambda x: len(x), reverse=True) # ordena a lista pelo tamanho das strings em ordem inversa

len(linguagens) # retorna o número de elementos da lista

sorted(linguagens, key=lambda x: len(x)) # retorna uma nova lista ordenada pelo tamanho das strings
sorted(linguagens, key=lambda x: len(x), reverse=True) # retorna uma nova lista ordenada pelo tamanho das strings em ordem inversa