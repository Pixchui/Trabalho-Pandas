import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

df = pd.read_csv('Pokemon.csv')

#1) Gráfico de barras para mostrar a distribuição dos tipos de Pokémon com legendas e cores diferentes.
'''
tipo = df['Type 1'].value_counts()
colors = ['blue', 'gray', 'purple', 'green', 'red', 'darkgreen', 'yellow', 'sienna', 'orange', 'magenta', 'brown', 'navy', 'teal', 'pink', 'cyan']

plt.figure(figsize=(8, 8))
plt.bar(tipo.index, tipo.values, color=colors)
plt.xlabel('Tipo de Pokémon')
plt.ylabel('Quantidade')
plt.title('Distribuição dos Tipos de Pokémon')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
'''

#2) Gráfico de histograma para mostrar a distribuição dos pontos totais dos Pokémon.

plt.figure(figsize=(8, 6))
plt.hist(df['Total'], bins=20, color='navy', edgecolor='black')
plt.xlabel('Pontos Totais')
plt.ylabel('Quantidade de Pokémon')
plt.title('Distribuição dos Pontos Totais dos Pokémon')
plt.grid(axis='y', alpha=0.5)
plt.show()