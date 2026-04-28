import pandas as pd

df = pd.read_csv("dados.csv")
#print(df["preco"])

#print(df["preco"].mean())
#print(df["produto"].count())
print(df.describe())