import numpy as np

novo_array = np.arange(10)
print(novo_array)
mascara = novo_array < 7
print(mascara)
print(novo_array[mascara])
print(novo_array[novo_array != 5])
print(np.where(novo_array>4))
print(np.extract(novo_array>4, novo_array))