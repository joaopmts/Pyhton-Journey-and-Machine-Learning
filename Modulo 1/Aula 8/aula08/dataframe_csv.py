#importar pandas, numpy e matplotlib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
import xlwt
local = f"{os.path.dirname(__file__)}\\files\\Pokemon.csv"
#importar arquivo Pokemon.csv, usando as colunas Name, Type 1, HP e Attack e os nomes dos pokemons como índices
data_frame = pd.read_csv(local, usecols=["Name", "Type 1", "HP", "Attack"], index_col=["Name"])
print(data_frame)
#Exibir quantos pokemons possuem valores de VIDA que nenhum outro tenha. Exibir quais são esses valores.
print(f"Existem {data_frame['HP'].nunique()} valores únicos de vida")
print(f"Existem os seguintes valores únicos de vida: {data_frame['HP'].unique()}")
#Resumo estatístico.
print(data_frame.describe())
print(data_frame["Type 1"].describe())
#Exibir a lista de pokemons que seja de um tipo informado pelo usuário
tipo = input("Informe o tipo de pokemon que deseja visualizar! ")
print(data_frame[data_frame["Type 1"].isin([tipo])])
#Plotar um gráfico com a distribuição de tipos de pokemons
histograma = data_frame["Type 1"].hist()
plt.show()
#Gravar a imagem do gráfico
arquivo = histograma.get_figure()
arquivo.savefig("pokemons.jpg")
#Exibir o pokemon mais comum da lista
print(data_frame["Type 1"].describe().top)
#Exibir os dados em formato JSON
print(data_frame.to_json())
#Exportar o dataframe para CSV e HTML
data_frame.to_csv("data_frame.csv")
data_frame.to_html("data_frame.html")
data_frame.to_excel("data_frame.xls")