import logging

logging.basicConfig(level=logging.INFO)

def processar_dados():
    logging.info("Iniciando o processamento dos dados.")
    vendas = [100,200,150]

    total = sum(vendas)
    logging.info(f"Total de vendas: {total}")

processar_dados()