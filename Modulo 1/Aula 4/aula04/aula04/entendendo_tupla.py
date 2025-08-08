tupla = (150, 900)

#exibir
print(tupla)
print(tupla[0])
for valor in tupla:
    print(valor)

#operações
print(tupla.index(900))
print(tupla.count(900))

#desempacotando valores
x, y = tupla
print(f"X={x}   Y={y}")