print("Hello world!")

nome = input("Por favor, informe o seu nome")
#A linha abaixo esta errada! Nunca fazer assim:
print("Boa noite, " + nome)

#usando format
print("Boa noite, {}".format(nome))
#usando f-string
print(f"Boa noite, {nome}")

