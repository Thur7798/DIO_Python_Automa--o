import pandas as pd

url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"

df = pd.read_csv(url)

#print(df.isnull().sum())

df_limpo = df.dropna()

#print(df_limpo.head())

df["Age"] = df["Age"].fillna(df["Age"].mean())
#print(df['Age'].isnull().sum())

