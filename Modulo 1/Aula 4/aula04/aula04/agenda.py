agenda = {
    "Darth Vader":{
        "email":"darth@vader.com",
        "telefone": "11 1234 5678"
    }
}

nome_contato = input("Insira o nome do seu novo contato")
email = input("Insira o email do seu novo contato")
telefone = input("Insira o telefone do seu novo contato")

agenda[nome_contato] = {
    "email":email,
    "telefone":telefone
}

print(agenda.items())
for contato, formas in agenda.items():
    print(formas.items())
    for nome_forma, forma in formas.items():
        print(f"Você pode falar com {contato} através do {nome_forma} {forma}")


buscado = input("Informe o nome do contato que você deseja visualizar")
if buscado in agenda.keys():
    for chave, valor in agenda[buscado].items():
        print(f"{chave} --- {valor}")
else:
    print("O contato não existe na agenda")
