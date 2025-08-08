import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt

caminho = "{}\\files\\AB_US_2020.csv".format(os.path.dirname(__file__))
#Tarefa 1
imoveis = pd.read_csv(caminho, usecols=["id", "name", "host_id", "host_name","room_type", "price", "number_of_reviews", "city"],  index_col="id")
print(imoveis)
print("\n\n")

#Tarefa 2
preco = float(input("Qual é o valor limite do imóvel buscado?"))
print(imoveis[imoveis["price"]<=preco].sort_values(["number_of_reviews"], ascending=False))
print("\n\n")
#Tarefa 3
print("Existem {} hosts únicos com imóveis cadastrados".format(imoveis["host_id"].nunique()))
total_imoveis_host = imoveis["host_id"].value_counts()
host_mais_imoveis = total_imoveis_host.index[0]
imoveis_host_mais_imoveis = imoveis[imoveis["host_id"] == host_mais_imoveis]
print("O host com mais imóveis cadastrados é {}, com id {}".format(imoveis_host_mais_imoveis["host_name"].iloc[0], host_mais_imoveis))


print("\n\n")
#Tarefa 4
imoveis_entire_ny = imoveis[(imoveis["room_type"] == "Entire home/apt") & (imoveis["city"] == "New York City")]
print("A média de preços de Apartamentos ou Casas inteiras em Nova York é de US${:.2f}".format(imoveis_entire_ny["price"].mean()))
print("\n\n")
#Tarefa 5
imoveis_private_no = imoveis[(imoveis["room_type"] == "Private room") & (imoveis["city"] == "New Orleans")]
#o pd.cut vai dividir em 10 pedaços, usando os valores da coluna "price"
imoveis_private_no["price_interval"] = pd.cut(imoveis_private_no["price"], bins=10, precision=2)
#print(imoveis_private_no["price_interval"].value_counts())



imoveis_private_no["price_interval"].value_counts().plot(title="Quantidade de quartos por faixa de preço",  kind="bar", rot=15, grid=True, legend=False, xlabel="Valores (US$)", ylabel="Quartos")

plt.show()

