#Faça um programa que gere uma tabela de multiplicação,a famosa tabuada.
#O programa deverá pergunta ao usuario qual tabuada ele quer e até qual
#Valor a tabuada será mostrada, sempre começando pelo zero. (geralmente de zero ao dez)
tabuada = int(input("Qual tabuada será gerada? "))
limite = int(input("Até qual valor iremos calcular? "))
for numero in range(0, limite + 1):
    print(f"{tabuada}x{numero}={tabuada*numero}")