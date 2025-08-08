lista = ["Wolverine", "Cyclops", "Professor X"]
#exibição
print(lista)
print(lista[-1])
print(lista[0:2])
for xmen in lista:
    print(xmen)
#inserindo
lista.append("Fera")
print(lista)
lista.insert(1, "Vampira")
print(lista)
lista[1] = "Jubileu"
print(lista)

#Operações bacanas
print(lista.index("Cyclops"))
lista.append("Cyclops")
print(lista)
print(lista.count("Yoda"))
print(len(lista))

lista.reverse()
print(lista)
lista.sort(reverse=True)
print(lista)

#removendo
lista.pop()
print(lista)
lista.pop(1)
print(lista)
del lista[1:3]
print(lista)
lista.clear()
print(lista)