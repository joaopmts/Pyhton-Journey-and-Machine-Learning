from time import sleep

texto = "Há muito tempo atrás, numa galáxia muito, muito distante"

for letra in texto:
    print(letra, end="", flush=True)
    sleep(0.1)