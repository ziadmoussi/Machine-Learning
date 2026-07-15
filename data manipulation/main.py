import pandas as pd

df = pd.read_csv("data/students.csv")

print(df)

print(df.head(4))

print(df.tail(4))

df.info()

print(df.describe())

print(df["Nom"])

print(df["Age"])

print(df[["Nom", "Filiere"]])