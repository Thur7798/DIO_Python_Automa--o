try:
    numero = 10/0
    print(numero)
except ZeroDivisionError:
    print("Erro: Divisão por zero não é permitida.")

try:
    numero = int("10")
    print(numero)
except ValueError:
    print("Erro de conversão")
finally:
    print("Execução finalizada")