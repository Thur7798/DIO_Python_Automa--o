import pandas as pd

url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"

df = pd.read_csv(url)
df['Age'] = df['Age'].fillna(df['Age'].mean())

df["Age_log"] = df["Age"].apply(lambda x: x)

#print(df["Age_log"])

df["Fare_normalized"] = (df["Fare"] - df["Fare"].min()) / (df["Fare"].max() - df["Fare"].min())

print(df.head())