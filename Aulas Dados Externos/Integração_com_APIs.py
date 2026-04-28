import requests 
import json

url = "https://api.agify.io?name=Arthur"

resposta = requests.get(url)

print(resposta.status_code)
print(resposta.text)
print("\n")

dados = resposta.json()
print(dados)

print("Nome : ", dados["name"])
print("Idade : ", dados["age"])
print("Número de registro: " , dados["count"])

#Salvando dados da api
with open("dados_api.json", "w") as arquivo:
    json.dump(dados, arquivo)
