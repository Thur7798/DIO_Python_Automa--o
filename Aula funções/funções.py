def exibir_mensagem():
    print("Olá, mundo!")

def exibir_mensagem2(nome):
    print(f"Olá, {nome}!")

def exibir_mensagem3(nome = "Thur"):
    print(f"Seja bem vindo, {nome}!")

exibir_mensagem() #chama a função exibir_mensagem, que imprime "Olá, mundo!"
exibir_mensagem2("Arthur") #chama a função exibir_mensagem2
exibir_mensagem3() #chama a função exibir_mensagem3 sem passar um argumento, então o valor padrão "Thur" é usado
exibir_mensagem3("Maria") #chama a função exibir_mensagem3 passando o argumento "Maria", que substitui o valor padrão "Thur" e imprime "Seja

def calcular_total(numeros):
    return sum(numeros)

def retorn_antecessor_e_sucessor(numero):
    antecessor = numero - 1
    sucessor = numero + 1
    return antecessor, sucessor


calcular_total([1, 2, 3, 4, 5]) #chama a função calcular_total passando uma lista de números e retorna a soma desses números
retorn_antecessor_e_sucessor(10) #chama a função

def salvar_carro(marca, modelo, ano, placa):
    print(f"Carro inserido com sucesso ! {marca} / {modelo} / {ano} / {placa}")

salvar_carro("Toyota", "Corolla", 2020, "ABC-1234") #chama a função salvar_carro passando os argumentos correspondentes para marca, modelo, ano e placa do carro, e imprime uma mensagem de sucesso com as informações do carro inserido
salvar_carro(marca="Honda", modelo="Civic", ano=2019, placa="XYZ-5678") #chama a função salvar_carro usando argumentos nomeados, o que permite passar os argumentos em qualquer ordem, e imprime uma mensagem de sucesso com as informações do carro inserido
salvar_carro(**{"marca": "Ford", "modelo": "Mustang", "ano": 2021, "placa": "DEF-9012"}) #chama a função salvar_carro usando o operador de desempacotamento ** para passar um dicionário como argumentos nomeados, e imprime uma mensagem de sucesso com as informações do carro inserido

def exibir_poema(data_extenso, *args, **kwargs):
    texto = "\n".join(args)
    meta_dados = "\n".join([f"{chave.title()} : {valor}" for chave, valor in kwargs.items()])
    mensagem = f"{data_extenso} \n\n{texto}\n\n{meta_dados}"
    print(mensagem)

exibir_poema("Zen of python", "Beautiful is better than ugly.", "Explicit is better than implicit.", "Simple is better than complex.", autor="Tim Peters", ano=1999) #chama a função exibir_poema passando uma string para data_extenso, várias strings para args e um dicionário para kwargs, e imprime o poema formatado com os dados fornecidos