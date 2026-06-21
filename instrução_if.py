#Controle de Decisão - Instrução If
print("--------------------------")
print("Verificador de Temperatura")
print("--------------------------")
temp = eval(input("Digite uma temperatura: "))
if temp >= 40:
    print("Esta muito calor")
elif temp > 30:
    print("Esta agradavel")
else:
    print("Esta frio")