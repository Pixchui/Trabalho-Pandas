import pandas as pd
import numpy as np

df = pd.read_csv('Pokemon.csv')

#A) Filtros:

'''
#Filtro 1: Pokémons do tipo "Normal" E com Speed > 80: (Mostrar apenas as colunas "Name", "Type 1", "Speed")

filtro1 = (df['Type 1'] == 'Normal') & (df['Speed'] > 80)
poke_filtro1 = df.loc[filtro1, ['Name', 'Type 1', 'Speed']]
print(f'Quantidade de pokémons do tipo "Normal" E com Speed > 80: {filtro1.sum()}')
print(poke_filtro1.head())


#Filtro 2: Pokémons com HP > 120 OU Attack > 130: (Mostrar apenas as colunas "Name", "HP", "Attack")

filtro2 = (df['HP'] > 120) | (df['Attack'] > 130)
poke_filtro2 = df.loc[filtro2, ['Name', 'HP', 'Attack']]
print(f'Quantidade de pokémons com HP > 120 OU Attack > 130: {filtro2.sum()}')
print(poke_filtro2.head())


#Filtro 3: Pokémon do tipo segundário "Flying" que NÃO tem total de stats > 400: (Mostrar apenas as colunas "Name", "Type 2", "Total")

filtro3 = (df['Type 2'] == 'Flying') & ~(df['Total'] > 400)
poke_filtro3 = df.loc[filtro3, ['Name', 'Type 2', 'Total']]
print(f'Quantidade de pokémons do tipo segundário "Flying" que NÃO tem total de stats > 400: {filtro3.sum()}')
print(poke_filtro3.head())
'''

#B) Ordenação:
'''

#Ordenar os pokémons por "Defense" em ordem decrescente e mostrar as 10 primeiras linhas e 10 últimas linhas. 
# (Aparecer apenas as colunas "Name", "Defense")

poke_A = df.sort_values('Defense', ascending=False)
print('Pokémons ordenados por "Defense" em ordem decrescente (Maiores):')
print(poke_A[['Name', 'Defense']].head(10))

poke_B = df.sort_values('Defense', ascending=True)
print('Pokémons ordenados por "Defense" em ordem decrescente (Menores):')
print(poke_B[['Name', 'Defense']].head(10))

'''

#C) Agrupamento e Agregação:
'''

#1) Agrupar os pokémons por "Type 1" e calcular a média de "Attack" para cada tipo primário.

poke1 = df.groupby('Type 1')['Attack'].mean().reset_index()
poke_g1 = poke1.sort_values('Attack', ascending=False)
print(f'Média de "Attack" para cada tipo primário (Ordenado por Attack):')
print(poke_g1)

#2) Agrupar os pokémons por "Type 1" e calcular a soma total de "HP" para cada tipo primário.

poke2 = df.groupby('Type 1')['HP'].sum().reset_index()
poke_g2 = poke2.sort_values('HP', ascending=False)
print(f'Soma total de "HP" para cada tipo primário (Ordenado por HP):')
print(poke_g2)

'''
#D) Operações usando Numpy:

#1) Calculo de desvio padrão e variância para a coluna "Attack".

std_attack = np.std(df['Attack'])
var_attack = np.var(df['Attack'])

print(f'Desvio padrão de "Attack": {std_attack:.2f}')
print(f'Variância de "Attack": {var_attack:.2f}')

#2) Normalização da coluna "HP" usando a fórmula: (HP - HP.min) / (HP.max - HP.min).

df['HP_Normalized'] = (df['HP'] - df['HP'].min()) / (df['HP'].max() - df['HP'].min())
df['HP_Normalized'] = df['HP_Normalized'].astype(np.float64)

print(f'{df[['Name', 'HP', 'HP_Normalized']].sort_values('HP_Normalized', ascending=False).head()}')

#3) Criar uma nova coluna chamada "Power" que é calculada como a média dos stats "Attack", "Sp. Atk" e "Speed".

df['Power'] = df[['Attack', 'Sp. Atk', 'Speed']].mean(axis=1)
df['Power'] = df['Power'].astype(np.int64)
print(df[['Name', 'Attack', 'Sp. Atk', 'Speed', 'Power']].sort_values('Power', ascending=False).head())

df.to_csv('Pokemon.csv', index=False)
