# w = write (escrita) - cria um novo arquivo ou sobrescreve um arquivo existente
#r = read (leitura) - abre um arquivo para leitura
#a = append (anexar) - abre um arquivo para escrita, mas mantém o conteúdo existente
#open() é uma função embutida em Python que é usada para abrir arquivos. Ela retorna um objeto de arquivo que pode ser usado para ler ou escrever no arquivo, dependendo do modo especificado.
#O bloco with é usado para garantir que o arquivo seja fechado corretamente após a operação, mesmo que ocorra um erro durante a manipulação do arquivo. Ele é uma forma mais segura e eficiente de lidar com arquivos em Python.
#write() é um método do objeto de arquivo que é usado para escrever uma string no arquivo. Ele pode ser chamado várias vezes para escrever várias linhas ou partes de texto no arquivo.
#read() é um método do objeto de arquivo que é usado para ler o conteúdo do arquivo como uma string. Ele lê todo o conteúdo do arquivo e retorna como uma única string. Se o arquivo for grande, pode ser mais eficiente usar outros métodos de leitura, como readline() ou readlines(), para ler o arquivo em partes.

with open ("dados.txt", "w") as arquivo:
    arquivo.write("Python é uma linguagem poderosa.\n")
    arquivo.write("Estamos aprendendo arquivos.")

with open ("dados.txt", "r") as arquivo:
    conteudo = arquivo.read()

with open ("dados.txt", "r") as arquivo:
    for linha in arquivo:
        print(linha.strip())


print("\n" + conteudo)


#Escrevendo um arquivo
with open("relatorio.txt", "w") as arquivo:
    arquivo.write("Relatório de vendas\n")
    arquivo.write("Total: 1500")

#Adicionando conteudo ao arquivo
with open("relatorio.txt", "a") as arquivo:
    arquivo.write("\nNovo registro adicionado")

#Lendo linha por linha
with open("relatorio.txt", "r") as arquivo:
    for linha in arquivo:
        print(linha.strip())

