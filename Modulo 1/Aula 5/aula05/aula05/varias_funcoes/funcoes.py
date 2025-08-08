def tem_items(estrutura):
    if type(estrutura) == list or type(estrutura) == tuple:
        return True
    return False

def agenda_para_texto(agenda):
    agenda_texto = ""
    for nome, contatos in agenda.items():
        agenda_texto =f"{agenda_texto}\n{nome}"
        for contato, valor in contatos.items():
            agenda_texto = f"{agenda_texto}\n{contato.upper()}"
            # print(f"{valor}")
            if tem_items(valor):
                numero = 1
                for item in valor:
                    agenda_texto = f"{agenda_texto}\n\t{numero} - {item}"
                    numero = numero + 1
            else:
                agenda_texto = f"{agenda_texto}\n{valor}"
        agenda_texto = f"{agenda_texto}\n------------------"
    return agenda_texto



