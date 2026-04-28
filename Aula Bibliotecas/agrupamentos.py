import pandas as pd
import matplotlib.pyplot as plt

dados = {
    "produtos" : ["Notebook", "Teclado", "Tablet", "Tablet", "Teclado"],
    "preços" : [2500, 1500, 1200, 800, 200]
}
 
df = pd.DataFrame(dados)
#print(df.groupby("produtos").mean())

produtos = ["Notebook", "Mouse", "Teclado"]
vendas = [15,50,30]
#plt.bar(produtos, vendas)
#plt.show()

x = [1,2,3,4,5]
y = [2, 4, 5, 4, 5]
#plt.scatter(x, y)
#plt.show()



plt.bar(df["produtos"], df["preços"])
plt.show()
