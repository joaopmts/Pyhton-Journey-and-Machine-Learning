import pandas as pd
import numpy as np
import os

caminho = "{}\\files\\Android_Permission.csv".format(os.path.dirname(__file__))
#Tarefa 1
aplicativos = pd.read_csv(caminho, usecols=["App", "Category", "Default : Access all system downloads (S)", "Your messages : edit SMS or MMS (D)", "Default : delete other applications' data (S)", "Package"]).drop_duplicates("Package").set_index("Package")
print(aplicativos)

#Tarefa 2
if len(aplicativos[aplicativos["Default : Access all system downloads (S)"]==1]) > 0:
    print("\n\nExistem aplicativos capazes de acessar todos os downloads do sistema")
else:
    print("\n\nNão existem aplicativos capazes de acessar todos os downloads do sistema")

#Tarefa 3
print("\n\nOs aplicativos capazes de deletarem dados de outras aplicações são:")
aplicativos_deletam = aplicativos[aplicativos["Default : delete other applications' data (S)"] == 1]
print(aplicativos_deletam[["App", "Category"]])
print("A categoria com mais aplicativos capazes de deletar dados de outras aplicações é {}, com um total de {} aplicativos".format(aplicativos_deletam["Category"].describe().top, len(aplicativos_deletam[aplicativos_deletam["Category"] == "Business"])))
#Tarefa 4

aplicativos_sms_deletam =  aplicativos[(aplicativos["Default : delete other applications' data (S)"] == 1) & (aplicativos["Your messages : edit SMS or MMS (D)"] == 1)]
print("\n\nO aplicativo capaz de deletar dados de outras aplicações e editar dados de SMS é {}, com o pacote {}".format(aplicativos_sms_deletam["App"].values[0], aplicativos_sms_deletam["App"].index[0]))
