import csv
import requests
total = 0
with open('vendas.txt', 'w') as f:
    f.write("100\n200\n150\n300")

with open('vendas.txt', 'r') as f:
    for linha in f:
        valor = int(linha.strip())
        total += valor

#print(f"Total de vendas: {total}")

url = "https://api.agify.io?name=Arthur"

resposta = requests.get(url)
dados = resposta.json()
print(dados)



