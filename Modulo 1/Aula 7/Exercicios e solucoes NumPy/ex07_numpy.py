import numpy as np
import os

def abrir_arquivo(nome_arquivo):
    caminho = "{}\\files\\{}".format(os.path.dirname(__file__), nome_arquivo)
    with open(caminho, "r", encoding="utf8") as arquivo:
        lista = arquivo.read().splitlines()
    return lista

arr_treinamento = np.array(abrir_arquivo("funcionarios_treinamento.txt"))
arr_projeto = np.array(abrir_arquivo("funcionarios_projeto.txt"))
#print(arr_treinamento)
#print(arr_projeto)

arr_alocados = np.intersect1d(arr_treinamento, arr_projeto)
arr_nao_alocados = np.setxor1d(arr_alocados, arr_treinamento)
print("Os seguintes colaboradores fizeram o treinamento e não foram alocados em projetos que poderiam usar os conteúdos estudados")
print(arr_nao_alocados)
print("\n\nOs seguintes colaboradores fizeram o treinamento e foram alocados em projetos que utilizam os conhecimentos")
print(arr_alocados)