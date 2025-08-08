import numpy as np
novo_array = np.arange(50)
#Exibindo intervalos ou valores específicos
print(novo_array)
print(novo_array[15])
print(novo_array[3:7])
print(novo_array[-1])
print(novo_array[7:])

novo_array = novo_array.reshape(5, 10)
print(novo_array)
print(novo_array[3, 5])
print(novo_array[2:6, 5])
print(novo_array[3:, 2:4])
print(novo_array[[2, 4]])

#iterando array
print(novo_array)
for elemento in np.nditer(novo_array):
    print(elemento)

#operações matemáticas
novo_array = np.arange(10)
array2 = np.ones(10)
print(novo_array)
print(array2)
resultado = novo_array + array2
print(resultado)

print(np.add(novo_array, array2))
print(np.subtract(novo_array, array2))
print(np.multiply(novo_array, array2))
print(np.divide(novo_array, array2))

print(np.add(novo_array[0:5], novo_array[5:]))

print(np.power(novo_array, 2))
print(np.mod(novo_array, 2))

#Outras operações
novo_array = np.arange(50).reshape(5, 10)
print(novo_array)
print(np.amax(novo_array, axis=1))
print(np.amin(novo_array, axis=1))
print(np.sum(novo_array))
print(np.mean(novo_array))
print(np.median(novo_array))
print(np.percentile(novo_array, 100))

novo_array = np.array([5, 13, -1, 9, 7])
print(novo_array)
print(np.sort(novo_array))
print(np.argsort(novo_array))
print(np.argmax(novo_array))
