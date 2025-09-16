import polars as pl 


df = pl.read_json("telemetria.json")

#mostra as 5 primeiras linhas
print(df.head())

#mostra os tipos de cada coluna float int etc
print(df.dtypes)

#ver infos básicas como as variaveis 
print(df.describe())

