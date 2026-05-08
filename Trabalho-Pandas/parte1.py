import pandas as pd

#Abrir o arquivo CSV usando Pandas
df = pd.read_csv('Pokemon.csv')

#Exibir as primeiras 5 linhas do Arquivo
print(df.head())

#Exibir o número de linhas e colunas do arquivo
print(df.shape)

#Exibir os tipos de dados de cada coluna
print(df.dtypes)

#Exibir informações gerais sobre o Arquivo
print(df.info())

#Exibir estatísticas descritivas do Arquivo
print(df.describe())