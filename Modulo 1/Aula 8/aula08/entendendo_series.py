#Importar pandas e numpy
import numpy as np
import pandas as pd
#criar a série sem índices nomeados
serie_dados = pd.Series([10, 15, 30])
print(serie_dados)
#criar uma série com índices nomeados com base em um array
novo_array = np.array([10, 15, 30])
serie_dados = pd.Series(novo_array, index=np.array(["Huguinho", "Zezinho", "Luizinho"]))
print(serie_dados)

#criar uma série com índices nomeados com base em uma lista
novo_array = np.random.randint(0, 1000, 11)
indices = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K"]
nova_serie = pd.Series(novo_array, index=indices)
#exibir a série
print(nova_serie)
#Exibir o cabeçalho
print(nova_serie.head(3))
#exibir o final
print(nova_serie.tail(4))

#Exibir uma linha específica
print(nova_serie["H"])
#Exibir o resumo estatístico
#nova_serie = pd.Series(["André", "Juquinha", "Pedrinho", "André"])
print(nova_serie.describe())
#Exibir dados do resumo estatístico separadamente
print(nova_serie.describe()["max"])