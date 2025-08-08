from datetime import datetime

ano = int(input("Informe o seu ano de nascimento"))
ano_atual = datetime.now().year

idade = ano_atual - ano

print(f"Ao final deste ano voc tera {idade}")
