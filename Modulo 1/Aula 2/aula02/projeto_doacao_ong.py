#O estatuto de uma ONG determina que todas as doações recebidas devem gerar um valor para investimento, para cobrir momentos de necessidade.
#O valor do investimento deve ser de 5% da doação. Porém, em casos em que as doações ultrapassem R$1000,00 o investimento deve ser de 15% da doação.
#Sua missão é criar um programa capaz de fazer os cálculos necessários e indicar quanto deve ser investido.
print("Gestor de Doacoes")
doacao = float(input("Por favor, informe o valor da doacao\n"))

if doacao >= 1000:
    investimento = doacao * 0.15
else:
    investimento = doacao * 0.05

uso_imediato = doacao - investimento
print(f"A doacao recebida foi de R${doacao:.2f}. Deste valor, R${investimento:.2f} deve ser investido e R${uso_imediato:.2f} pode ser usado imediatamente")

print("A doacao recebida foi de R${:.2f}. Deste valor, R${:.2f} deve ser investido e R${:.2f} pode ser usado imediatamente".format(doacao, investimento, uso_imediato))