import numpy as np
#criando vetor
lista = [1, 2, 3, 7]
novo_array = np.array(lista)
print(type(novo_array))
print(novo_array)

array_bidimensional = np.array([[1, 2, 3], [3, 2, 1]])
print(array_bidimensional)

array_bidimensional = np.array([[1., 2, 3], [3, 2, 1]])
print(array_bidimensional)

novo_array = np.array([1, 0, 3], dtype=np.bool_)
print(novo_array)

#gerando vetor
novo_array = np.arange(1, 50, 10) #gera um array com valores igualmente espaçados com base no valor inicial, final e no step fornecido
print(novo_array)
novo_array = np.arange(50)
print(novo_array)

novo_array = np.linspace(1, 50, 100) #gera um array com valores igualmente espaçados com base na quantidade de valores solicitada no ultimo argumento
print(novo_array)

novo_array = np.ones(7)
print(novo_array)

array_bidimensional = np.ones((5, 3))
print(array_bidimensional)

novo_array = np.zeros(7)
print(novo_array)

array_bidimensional = np.zeros((5, 3))
print(array_bidimensional)

novo_array = np.empty(7)
print(novo_array)

array_bidimensional = np.empty([8, 15])
print(array_bidimensional)

novo_array = np.full(7, 100)
print(novo_array)
array_bidimensional = np.full((3, 5), 100)
print(array_bidimensional)

matriz_identidade = np.eye(5)
print(matriz_identidade)

#Trabalhando com dimensões
print(array_bidimensional.flatten())

print(array_bidimensional.ravel("F"))

array_bidimensional = np.array([[6, 5, 4], [7, 8, 9]])
print(array_bidimensional)
print(np.transpose(array_bidimensional))
print(array_bidimensional.T)

array1 = np.array([1, 2, 3])
array2 = np.array([5, 6, 3])
array3 = np.concatenate((array1, array2))
print(array3)

print(np.hstack((array1, array2)))
print(np.vstack((array1, array2)))

novo_array = np.arange(10).reshape(2,5)
print(novo_array)