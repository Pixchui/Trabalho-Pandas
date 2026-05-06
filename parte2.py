import pandas as pd

df = pd.read_csv('Pokemon.csv')

print(df.shape)
print(df.info())

#Identificar colunas com valores nulos.

print(df.isnull().sum())

#Valores nulos apenas na coluna "Type 2".
#Preencher valores nulos com a palavra "None".

'''
df_pre = df.fillna('None')

df_pre.to_csv('Pokemon.csv', index=False)
'''

#Decidimos preencher os valores nulos da coluna "Type 2" com a palavra "None" para indicar que 
# esses pokémons não possuem um segundo tipo.


#Verificar tipos de dados.

print(df.dtypes)

#Tudo está no formato certo.


#Remover colunas desnecessárias. Iremos remover as colunas "Generation" para simplificar a análise,
# como apenas iremos trabalhar com pokémons da primeira geração.

'''
df_l = df.drop(columns=['Generation'])
df_l.to_csv('Pokemon.csv', index=False)
'''


#Verificar se há valores duplicados.

print(df.duplicated().sum())

#Não há valores duplicados no arquivo.


#Exibir formato e informações gerais do arquivo depois das modificações.

print(df.shape)

print(df.info())