import datetime

agora = datetime.datetime.now()

#print("Script executado em:", agora)

def executar_relatorio():
    agora = datetime.datetime.now()

    print("Gerando relatório...")
    print("Horario: ", agora)

executar_relatorio()

def gerar_relatorio():
    vendas = [120, 200, 150, 300]

    total=sum(vendas)
    agora = datetime.datetime.now()
    print("Relatório de vendas gerado em:", agora)
    print("Total de vendas: ", total)

gerar_relatorio()