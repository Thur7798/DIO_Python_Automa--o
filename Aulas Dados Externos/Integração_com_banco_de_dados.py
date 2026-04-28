import sqlite3

#criando ou conectando com o banco de dados
conexao = sqlite3.connect('dados.db')

cursor = conexao.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS usuarios(
    nome TEXT,
    idade INTEGER)''')

conexao.commit()

#inserindo dados

cursor.execute("INSERT INTO usuarios (nome, idade) VALUES (?, ?)", ("Arthur", 20))
conexao.commit()

#lendo os dados

cursor.execute("SELECT * FROM usuarios")
dados = cursor.fetchall()

print(dados)