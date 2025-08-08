#Esta linha é um comentário. A gente coloca o símbolo de # 
# no começo das anotações que vão ser ignoradas pelo interpretador do Python para fazer anotações

#quando queremos exibir uma mensagem para o usuário, utilizamos a função print(). O \n pula linha
print("Este código é uma revisão das aulas 01 e 02 do \nmódulo de lógica de programação!")

#podemos solicitar entrada de texto ao usuário e armazenar o que ele digitar em uma variável através do input
nome = input("Digite seu nome para que possamos armazenar na variável chamada nome que acabamos de criar")

#é possível verificar o tipo de uma variável ou objeto utilizando a função type, veja:
print("Olá, {}! Seu nome foi armazenado na variável chamada nome que é do tipo {}".format(nome, type(nome)))

#na linha acima exibimos o conteúdo da variável nome e seu tipo dentro do texto utilizando o método
# format(). Podemos chegar ao mesmo resultado utilizando a notação f-string:
print(f"Olá, {nome}! Seu nome foi armazenado na vari;avel chamada nome que é do tipo {type(nome)}")

#Para armazenarmos o peso digitado pelo usuário, é necessário converter o resultado do
#input para um tipo numérico. Estamos usando float, pois peso tem casas decimais
peso = float(input("Por favor, digite o seu peso"))

#para armazenarmos o ano de nascimento do usuário, é necessário converter o resultado do 
#input para um tipo numérico. Estamos usando int, pois ano é um número inteiro
ano_nascimento = int(input("Por favor, informe seu ano de nascimento"))

#Podemos usar os operadores matemáticos para realizarmos operações entre as variáveis:
idade = 2022 - ano_nascimento

print(f"Ao final de 2022 você terá {idade} anos.")

#podemos comparar variáveis utilizando os operadores de >, <, ==. >=, <= ou !=

if nome == "Batman":
    print("Seu nome é Batman. Descobrimos isso utilizando o operador ==. Esta mensagem está sendo exibida porque o teste lógico deu verdadeiro e o if entrou neste print.")
else:
    print("Seu nome não é Batman. Descobrimos isso porque o if que comparava a variável nome ao texto Batman caiu no else, ou seja, o teste deu falso")

#As vezes precisamos fazer uma série de comparações, onde uma depende da anterior. Para isso podemos usar um
#if encadeado, como no caso do elif:
if peso >= 136:
    print("Você é tão ou mais pesado que o Darth Vader!")
elif peso >= 77:
    print("Você é mais leve que o Darth Vader, mas é tão ou mais pesado que o Luke Skywalker")
elif peso >= 75:
    print("Você é mais leve que o Luke Skywalker e o Darth Vader, mas é tão ou mais pesado que o C-3PO!")
else:
    print("Você é mais leve que Darth Vader, Luke Skywalker e C-3PO!")


#Também é possível unir mais de uma condição. Veja:
if peso >= 49 and peso <= 75:
    print("Você tem um peso maior ou igual ao da Princesa Leia e menor ou igual ao do C-3PO")
else:
    print("Seu peso é inferior ao da princesa Leia ou superior ao do C-3PO")

if idade >= 18 or idade < 12:
    print("Você com certeza não é um adolescente!")
else:
    print("Você é um adolescente!")