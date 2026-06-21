# Qual o menor preço dessa lista?
# preço: R$100,20, R$34,90, R$31,50, R$18,95
print(min(100.20, 34.90, 31.50, 18.95))

# Avalie se o número digitado pelo usuário é par ou ímpar.
# Se for par deve mostrar True, se ímpar False
numero_digitado = int(input("Digite um numero: "))
print(numero_digitado % 2 == 0)

# Verifique se o menor preço da lista é menor que R$20,00
print(min(100.20, 34.90, 31.50, 18.95) < 20)

# Converta Fahrenheit para Celsius
fahrenheit = float(input("Digite a temperatura em graus Fahrenheit: "))
celsius = (5 / 9) * (fahrenheit - 32)
print(f"A temperatura em graus Celsius é: {celsius:.2f}")