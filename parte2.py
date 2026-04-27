import pandas as pd

df = pd.read_csv('Pokemon.csv')

#Identificar colunas com valores nulos
print(df.isnull().sum())

#Preencher valores nulos com a palavra "None"
print(df.fillna('None', inplace=True))