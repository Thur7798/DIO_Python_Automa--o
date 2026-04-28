nome = "Python"

print(nome.upper()) # Deixa a string toda em maiúsculo
print(nome.lower()) # Deixa a string toda em minúsculo
print(nome.title()) # Deixa a primeira letra de cada palavra em maiúsculo

texto = "   Olá, Mundo!   "
print(texto.strip()) # Remove os espaços em branco no início e no final da string
print(texto.lstrip()) # Remove os espaços em branco no início da string
print(texto.rstrip()) # Remove os espaços em branco no final da string

menu = "Python"

print(menu.center(14, "-")) # Centraliza a string e preenche com o caractere especificado
print("-".join(menu)) # Junta os caracteres da string com o separador especificado
