#Faça um programa que simule um cofre tera uma senha pre-definida é o usuario tera três tentativas para acertar a senha.
#A cada tentativa errada o programa exibira a mensagem: Senha Incorreta. Tente Novamente
#Se ele acertar o programa exibira a mensagem: Senha Correta. Acesso Concedido
print("---------")
print("  COFRE  ")
print("---------")

senha = "12345"
tentativas = 3

for tentativas in range(tentativas):
    senha_digitada = input("Digite uma senha com cinco digitos:")
    if senha_digitada == senha:
        print("Senha Correta. Acesso Permitido")
        break
    else:
        print("Senha Incorreta. Tente Novamente")
else:
    print("Numero maximo de Tentativas Atingido!") 