# Funções

# Função sem retorno e sem passagem de parâmetro
def ola_mundo():
    "Função que mostra uma mensagem padrão na tela"
    print("ola_mundo")

ola_mundo()

# Função sem retorno e com passagem de parâmetro
def ola_mundo(name="User"):
    "Função que mostra um texto customizado na tela"
    print(f"Ola Mundo, meu nome é {name}")

name = input("Qual o seu nome? ")
ola_mundo(name)

# Função com retorno e com passagem de parâmetro
def soma(a, b):
    "Função que recebe dois números e realiza a soma entre eles"
    return a + b

resultado = soma(3, 4)
print(resultado)