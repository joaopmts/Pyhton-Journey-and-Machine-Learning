import numpy as np
import os
caminho = "{}\\files\\dinheiro_lanche.txt".format(os.path.dirname(__file__))
with open(caminho, "r", encoding="utf8") as arquivo:
	lista_dinheiro = arquivo.read().splitlines()


#ex05
arr_dinheiro = np.array(lista_dinheiro, dtype=np.float64)
print(arr_dinheiro)
quantidade_dias = np.count_nonzero(arr_dinheiro == 20)
print("Por {} dias a criança recebeu R$20,00".format(quantidade_dias))

#ex06
valor = float(input("Para qual valor deseja saber as ocorrências?"))
quantidade_dias = np.count_nonzero(arr_dinheiro == valor)
print("Por {} dias a criança recebeu R${:.2f}".format(quantidade_dias, valor))