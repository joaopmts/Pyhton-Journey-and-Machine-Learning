dicionario = {
    "nome":"Andre",
    "altura":1.65,
    "nascimento":1989
}

#exibindo
print(dicionario["nome"])
print(dicionario.get("estado civil"))
print(dicionario)

#inserindo
dicionario["estado civil"] = "casado"
print(dicionario)
dicionario["nome"] = "André"
print(dicionario)
print(dicionario.setdefault("peso", 88))
print(dicionario)

#Operacoes
print(dicionario.values())
print(dicionario.keys())
print(dicionario.items())

for valor in dicionario.values():
    print(valor)

for chave in dicionario.keys():
    print(chave)

for chave, valor in dicionario.items():
    print(f"{chave} --- {valor}")

#removendo
dicionario.pop("peso")
print(dicionario)
dicionario.popitem()
print(dicionario)
dicionario.clear()
print(dicionario)