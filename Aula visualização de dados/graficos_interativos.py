import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"

df = pd.read_csv(url)

#plt.scatter(df["total_bill"], df["tip"])

#plt.xlabel("Conta total")
#plt.ylabel("Valor da gorjeta")
#plt.title("Relação entre conta e gorjeta")
#plt.show( )

# sns.scatterplot(data=df, x="total_bill", y="tip")
# plt.show()

# fig = px.scatter(
#     df,
#     x="total_bill",
#     y="tip",
#     labels={
#         "total_bill" : "Conta Total",
#         "tip" : "Valor da gorjeta",
#         "day" : "Dia"
#     },
#     color="day",
#     title="Relação entre conta e gorjeta"
# )

# fig.show()

# plt.figure(figsize=(8,5))
# plt.bar(df["day"], df["tip"], color="green")

# plt.title("Gorjeta por dia")

# plt.xlabel("Dia")
# plt.ylabel("Gorjeta")
# plt.show()

# fig, ax = plt.subplots(1,2,figsize=(10,4))

# sns.histplot(df["total_bill"], ax=ax[0])
# ax[0].set_title("Distribuição da conta")

# sns.boxplot(data=df, x="day", y="tip", ax=ax[1])
# ax[1].set_title("Gorjetas por dia")

# plt.show()

# fig = px.scatter(
#     df,
#     x = "total_bill",
#     y = "tip",
#     color = "day",
#     size = "size",
#     hover_data = ["sex", "time"],
#     title = "Relação entre conta e gorjeta"
# )

# fig.show()

# correlacao = df.corr(numeric_only=True)
# plt.figure(figsize=(8,6))

# sns.heatmap(
#     correlacao,
#     annot=True,
#     cmap="coolwarm"
# )

# plt.title("Correlação entre variáveis")

# plt.show()

# df = px.data.gapminder()

# fig = px.scatter(
#     df,
#     x = "gdpPercap",
#     y = "lifeExp",
#     size = "pop",
#     color = "continent",
#     hover_name = "country",
#     log_x = True,
#     animation_frame = "year",
#     title="Evolução do PIB e expectativa de vida"
# )

# fig.show()

# fig = px.choropleth(
#     df,
#     #locations="iso_alpha",
#     #color="lifeExp",
#     #hover_name="country",
#     #animation_frame="year",
#     #color_continuous_scale="Viridis",
#     title="Expectativa de vida no mundo"
# )

# fig.show()

fig = px.scatter(
    df,
    x="total_bill",
    y="tip",
    color="day",
    size="size",
    facet_col="time",
    title="Análise de gorjetas no restaurante"
)

fig.show()
