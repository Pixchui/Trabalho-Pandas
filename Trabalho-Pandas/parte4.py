import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv('Pokemon.csv')

#1 & 2) Gráfico de barras para mostrar a distribuição dos tipos de Pokémon com legendas e cores diferentes e
# Gráfico de histograma para mostrar a distribuição dos pontos totais dos Pokémon, com uma linha de densidade 
# para indicar a forma da distribuição. (Subplot para mostrar os dois gráficos lado a lado) (BONUS)
'''
tipo = df['Type 1'].value_counts()
colors = ['blue', 'gray', 'purple', 'green', 'red', 'darkgreen', 'yellow', 'sienna', 'orange', 'magenta', 'brown', 'navy', 'teal', 'pink', 'cyan']

plt.figure(figsize=(16, 8))
plt.subplot(1, 2, 1)
plt.bar(tipo.index, tipo.values, color=colors)
plt.xlabel('Tipo de Pokémon')
plt.ylabel('Quantidade')
plt.title('Distribuição dos Tipos de Pokémon')
plt.xticks(rotation=45)

plt.subplot(1, 2, 2)
sns.histplot(df['Total'], bins=10, kde=True, color='navy')
plt.xlabel('Pontos Totais')
plt.ylabel('Quantidade de Pokémon')
plt.title('Distribuição dos Pontos Totais dos Pokémon')
plt.grid(axis='y', alpha=0.5)
plt.tight_layout()

plt.savefig('grafico_barras_histograma.png')
plt.show()
'''

#3) Gráfico de dispersão para mostrar a relação entre os pontos de ataque e defesa dos Pokémon, 
# com cores diferentes para cada tipo.
'''
cores = ['green', 'red', 'blue', 'darkgreen', 'gray', 'purple', 'yellow', 'orange', 'pink', 'brown', 'magenta', 'sienna', 'navy', 'cyan', 'teal']

plt.figure(figsize=(8, 8))
sns.scatterplot(data=df, x='Attack', y='Defense', hue='Type 1', palette=cores)
plt.xlabel('Pontos de Ataque')
plt.ylabel('Pontos de Defesa')
plt.title('Relação entre Ataque e Defesa dos Pokémon')
plt.legend(title='Tipo de Pokémon', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.grid(alpha=0.5)
plt.tight_layout()

plt.savefig('grafico_dispersao.png')
plt.show()
'''

#4) Gráfico de pizza para mostrar a proporção de Pokémon de cada tipo segundário. ("None" deve ser considerado um tipo segundário válido e incluído na proporção
'''
tipo_secundario = df['Type 2'].fillna('None').value_counts()
colors = ['palegreen', 'purple', 'lightgray', 'orange', 'magenta', 'blue', 'pink', 'cyan', 'green', 'silver', 'sienna', 'brown'] 

plt.figure(figsize=(8, 8))
plt.pie(tipo_secundario.values, labels=tipo_secundario.index, colors=colors, autopct='%1.1f%%', startangle=0)
plt.title('Proporção de Pokémon por Tipo Secundário')
plt.axis('equal')
plt.savefig('grafico_pizza.png')
plt.show()
'''