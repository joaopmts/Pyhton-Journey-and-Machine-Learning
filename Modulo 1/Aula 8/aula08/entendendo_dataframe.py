#importar pandas e numpy
import pandas as pd
import numpy as np
#criar um índice de datas e um array aleatório de 6,4
indice_datas = pd.date_range("20220428", periods=6)
array = np.array(np.random.randint(1, 1000, 24)).reshape(6, 4)
#criar um dataframe com base no array para os valores, as datas como índices e uma lista de letras como colunas
data_frame = pd.DataFrame(array, index=indice_datas)

#Exibir o dataframe
print(data_frame)
#exibir a coluna 0

#Exibir o resumo estatístico
print(data_frame.describe())
#Exibir apenas a média