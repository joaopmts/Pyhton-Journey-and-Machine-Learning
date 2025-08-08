print("Calculadora de calorias")
total_calorias = 0

for refeicao in ["Café da manhã", "Almoço", "Jantar"]:
    calorias = int(input(f"Informe a quantidade de calorias ingeridas no {refeicao}"))
    total_calorias = total_calorias + calorias

media_calorias = total_calorias / 3

print(f"Ao longo do dia você consumiu um total de {total_calorias} calorias. Com uma média de {media_calorias:.2f} calorias por refeição.")