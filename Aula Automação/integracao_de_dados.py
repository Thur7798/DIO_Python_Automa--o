import sqlite3

conn = sqlite3.connect('dados.db')

cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS usuarios (
        nome TEXT,
        idade INTEGER
    )
 ''')

conn.commit()

#print("Tabela criada com sucesso!")

cursor.execute("INSERT INTO usuarios VALUES (?, ?)", 
               ("Arthur", 20))

conn.commit()

print("Dados inseridos com sucesso!")

cursor.execute("SELECT * FROM usuarios")
dados = cursor.fetchall()
print("Usuarios no banco: ")

for usuario in dados:
    print(usuario)

conn.close()