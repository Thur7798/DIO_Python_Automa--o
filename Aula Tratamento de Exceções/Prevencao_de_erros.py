numero = input("Digite um número: ")

if numero.isdigit():
    numero = int(numero)
    print(f"O número digitado foi: {numero}")
else:
    print("Erro: O valor digitado não é um número válido.")

try:
    numero = int(input("Digite um número: "))
    print(10/numero)
except ValueError:
    print("Erro: O valor digitado não é um número válido.")
except ZeroDivisionError:
    print("Erro: Não é possível dividir por zero.")