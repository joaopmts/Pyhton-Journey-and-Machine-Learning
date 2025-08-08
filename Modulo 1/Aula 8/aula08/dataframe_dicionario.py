#importar pandas e numpy
import pandas as pd
import numpy as np

#criar um dataframe de dicionário para representar o desempenho dos gerentes em uma gincana rotativa, onde cada dia um gerente diferente fica responsável pela loja.
#As colunas devem ser GERENTE (nomes dos 4 gerentes), AVALIAÇÃO(array aleatório de números inteiros entre 1 e 10), FATURAMENTO (array com os valores 350.99, 350.99, 480.80, 450.24), QUANTIDADE VENDIDA (array com os valores 12, 5, 6, 9) e CATEGORIA (tipo Categorical com os valores veterano, novato, novato, veterano.
dicionario = {
    "GERENTE": np.array(["Jaspion", "Goku", "Snarf", "Rick"]),
    "AVALIAÇÃO": np.random.randint(1, 11, 4),
    "FATURAMENTO": np.array([350.99, 350.99, 480.80, 450.24]),
    "QUANTIDADE VENDIDA": np.array([12, 5, 6, 9]),
    "CATEGORIA": pd.Categorical(["veterano", "novato", "novato", "veterano"])
}

#Os índices devem ser 4 datas
indice = pd.date_range("20220428", periods=4)

data_frame = pd.DataFrame(dicionario, index=indice)
#Exibir o dataframe completo
print(data_frame)


#Filtrar por cquantidade vendida > 6
print(data_frame[data_frame["QUANTIDADE VENDIDA"] > 6])
#Exibir os dados da coluna QUANTIDADE VENDIDA ordenados em ordem decrescente
print(data_frame.sort_values(by="QUANTIDADE VENDIDA", ascending=False))
print()
print(data_frame[["GERENTE", "AVALIAÇÃO"]])
print(data_frame["GERENTE"].describe())
#Exibir apenas os dados do dia 28-04-2022
print(data_frame.loc["2022-04-28"])
#Exibir os dados entre os dias 28-04-2022 e 30-04-2022
print(data_frame.loc["2022-04-28":"2022-04-30"])
#Exibir apenas os gerentes veteranos
print(data_frame[data_frame["CATEGORIA"].isin(["veterano", "expert"])])

#Exibir apenas o faturamento do dia 29-04-2022
print(data_frame.loc["2022-04-29"]["FATURAMENTO"])