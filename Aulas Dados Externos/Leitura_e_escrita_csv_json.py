import csv
import json

#criando arquivo csv
dados =[
    ["nome", "idade", "cidade"],
    ["Alice", 30, "São Paulo"],
    ["Bob", 25, "Rio de Janeiro"],
    ["Charlie", 35, "Belo Horizonte"]
]

with open("pessoas.csv", "w", newline="") as arquivo:
    writer = csv.writer(arquivo)
    writer.writerows(dados)


#lendo um csv

with open("pessoas.csv", "r") as arquivo:
    leitor = csv.reader(arquivo)
    for linha in leitor:
        print(linha)

print("\n\n")


#criando um json
dados_json = {
    "nome": "Alice",
    "idade": 30,
    "cidade": "São Paulo"
}

with open("pessoa.json", "w") as arquivo:
    json.dump(dados_json, arquivo)

#lendo um json

with open("pessoa.json", "r") as arquivo:
    dados_lidos = json.load(arquivo)
    print(dados_lidos)
