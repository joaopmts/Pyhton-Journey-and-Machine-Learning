agenda = {
    "Darth Vader":{
        "emails":"darth@vader.com",
        "telefones": ("11 1234 5678", "11 98765-4321")
    },
    "Luke Skywalker":{
        "emails": ["luke@skywalker.com", "pilot001@rebelalliance.com"],
        "telefones": "21 6543-1234",
        "endereço": "Lars Farm - Tatooine"
    },
    "Mestre Yoda":{
        "emails": ["thegreen@yoda.com", "master@temple.com"],
        "telefones": "31 7894-1234",
        "endereço": "Old Swamp - Dagobah"
    },
    "Imperador Palpatine":{
        "emails": "thebest@darkside.com.br"
    }
}

for nome, contatos in agenda.items():
    print(f"{nome}")
    for contato, valor in contatos.items():
        print(f"{contato.upper()}")
        #print(f"{valor}")
        if type(valor) == list or type(valor) == tuple:
            numero = 1
            for item in valor:
                print(f"\t{numero} - {item}")
                numero = numero + 1
        else:
            print(f"{valor}")
    print("------------------")