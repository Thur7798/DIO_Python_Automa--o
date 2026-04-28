import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
array = np.array([1, 2, 3, 4, 5])
print(array)

dados = {
    "nome" : ["Alice", "Bob", "Charlie"],
    "idade" : [25, 30, 35]
}

df = pd.DataFrame(dados)
print(df)

x = [1, 2, 3, 4]
y = [10, 20, 25, 30]
plt.plot(x, y)
plt.show()

