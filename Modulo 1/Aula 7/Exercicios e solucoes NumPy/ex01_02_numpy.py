import numpy as np

#ex01
arr_copas = np.arange(1930, 2019, 4)
print(arr_copas)

#ex02
arr_copas_2 = arr_copas[np.logical_and(arr_copas != 1942, arr_copas != 1946)]
print("\n\n")
print(arr_copas_2)