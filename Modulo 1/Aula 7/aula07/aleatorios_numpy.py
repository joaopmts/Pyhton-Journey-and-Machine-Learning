import numpy as np
import matplotlib.pyplot as plt

novo_array = np.random.randint(1, 39, 9)
print(novo_array)
print(type(novo_array))

novo_array = np.random.rand(1, 39) + 10
print(novo_array)
print(type(novo_array))

novo_array = np.random.randn(100)
print(novo_array)

#plt.hist(novo_array)
#plt.show()
novo_array = np.arange(10)
print(novo_array)
#print(np.random.shuffle()) #ver o que não está rolando
np.loadtxt("teste.txt")