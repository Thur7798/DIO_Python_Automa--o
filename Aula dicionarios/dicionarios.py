pessoa = {"nome" : "Arthur", "idade" : 20}
pessoa = dict(nome = "Arthur", idade = 20)
pessoa["telefone"] = "123456789" #adiciona um novo item ao dicionário

pessoa["nome"] #acessa o valor associado à chave "nome"
pessoa.get("nome") #outra forma de acessar o valor associado à chave "nome

pessoa["idade"] = 21 #atualiza o valor associado à chave "idade"

contatos ={
    "arthur@gmail.com" : {"nome" : "Arthur", "telefone" : "123456789"},
    "maria@gmail.com" : {"nome" : "Maria", "telefone" : "987654321"}
}

contatos["arthur@gmail.com"]["telefone"] #acessa o telefone do contato com email "

for chave in contatos:
    print(chave, contatos[chave]) #itera sobre as chaves do dicionário e imprime cada chave e seu valor associado

for chave, valor in contatos.items():
    print(chave, valor) #itera sobre as chaves e valores do dicionário usando o método items() e imprime cada chave e seu valor associado   

#contatos.clear() remove todos os itens do dicionário 
copia = contatos.copy() #cria uma cópia do dicionário contatos

dict.fromkeys(["a", "b", "c"], 0) #cria um novo dicionário com as chaves "a", "b" e "c" e o valor 0 para cada chave
contatos.get("arthur@gmail.com") #acessa o valor associado à chave "arthur@gmail.com
contatos.get("maria@gmail.com", {})
contatos.items() #retorna uma visão dos itens do dicionário, ou seja, uma lista de tuplas contendo as chaves e seus valores associados
contatos.keys() #retorna uma visão das chaves do dicionário
contatos.pop("maria@gmail.com", "não encontrado") #remove o item com a chave "maria@gmail.com" e retorna seu valor associado, ou retorna "não encontrado" se a chave não existir
#contatos.popitem() remove e retorna um par chave-valor aleatório do dicion
contatos.setdefault("nome", "Arthur") #se a chave "nome" não existir no dicionário, adiciona a chave com o valor "Arthur" e retorna o valor associado à chave "nome". Se a chave já existir, retorna o valor associado à chave sem modificá-lo
contatos.update({"arthur@gmail.com": {"nome": "Arthur", "telefone": "123456789"}}) #atualiza o dicionário contatos com os itens do dicionário fornecido como argumento. Se uma chave já existir, seu valor será atualizado com o valor do dicionário fornecido. Se uma chave não existir, ela será adicionada ao dicionário contatos com o valor correspondente do dicionário fornecido 

contatos.values() #retorna uma visão dos valores do dicionário 

"arthur@gmail.com" in contatos #verifica se a chave "arthur@gmail.com" existe no dicionário contatos

#del contatos["arthur@gmail.com"] remove o item com a chave "arthur@gmail.com" do dicionário contatos
