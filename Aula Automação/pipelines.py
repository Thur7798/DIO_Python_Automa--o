import pandas as pd

#url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"

#df= pd.read_csv(url)

#print(df.head())

#total_gorjeta = df['tip'].sum()
#print(f"Total de gorjetas: {total_gorjeta}")

#gorjetas_por_dia = df.groupby("day")["tip"].sum()
#print(f"Gorjetas por dia: \n{gorjetas_por_dia}")

def pipeline_automatizado():
    url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"
    df= pd.read_csv(url)

    total_gorjeta = df['tip'].sum() 

    relatorio = pd.DataFrame({
        "total_gorjeta": [total_gorjeta]
    })

    relatorio.to_csv("relatorio_gorjetas.csv", index=False)

    print("Pipeline executado com sucesso")
    print(f"Total de gorjetas: {total_gorjeta}")

pipeline_automatizado()

    