import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 30, 32]
plt.plot(x, y)
#plt.show()
 
numeros = np.array([1, 2, 3, 4, 5])
resultado = numeros * 2 
#print(resultado)

dados = {
    "produto" : ["Notebook", "Mouse", "Teclado"],
    "preco" : [2500, 150, 300]
}

df = pd.DataFrame(dados)
#print(df)
df.to_csv("dados.csv", index=False)

df = pd.read_csv("dados.csv")
print(df)