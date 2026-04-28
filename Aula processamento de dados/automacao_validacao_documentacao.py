import pandas as pd

url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"

df = pd.read_csv(url)
df["Age_log"] = df["Age"].apply(lambda x: x)
df["Age_log"].fillna(df["Age"].mean(), inplace=True)


def limpar_dados(df):
    df["Age"].fillna(df["Age"].mean(), inplace=True)
    df["Fare_normalized"] = (
        df["Fare"] - df["Fare"].min()
    ) / (
        df["Fare"].max() - df["Fare"].min()
    )
    return df

limpar_dados(df)
#print(df.head())

def validar_dataset(df):
    print("Linhas: ", df.shape[0])
    print("Colunas: ", df.shape[1])
    print("\nValores ausentes: ")

    print(df.isnull().sum())

validar_dataset(df) 
