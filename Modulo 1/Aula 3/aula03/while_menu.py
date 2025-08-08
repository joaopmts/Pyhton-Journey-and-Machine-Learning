opcao = 0

while opcao != 4:
    print("1 - Receber um elogio pessoal")
    print("2 - Receber um elogio profissional")
    print("3 - Receber um elogio físico")
    print("4 - Sair")
    opcao = int(input("Escolha a sua opção: "))

    if opcao == 1:
        print("Você é muito firmeza!")
    elif opcao == 2:
        print("Seus códigos são lindos!")
    elif opcao == 3:
        print("Os seus ossos tem uma ótima densidade!")
    else:
        print("Opção inválida")

