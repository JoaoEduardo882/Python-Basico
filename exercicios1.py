#Calcule a soma dos numeros 10 ao 14
soma = 10+11+12+13+14
print(soma)

#Calcule a media dos numeros 10,15,20
media = (10 + 15 + 20) / 3
print(media)

#Peça para o usuario digitar duas notas de zero a dez e o peso das notas e calcule a media poderadas entre elas
#Exemplo: media =(nota1*peso1+nota2*peso2) / (peso1 + peso2)
#Lembrando que a media precisa ser dez.
nota1 = float(input("Digite sua primeira nota: "))
peso1 = float(input("Qual o peso da sua primeira nota? "))

nota2 = float(input("Digite sua segunda nota: "))
peso2 = float(input("Qual o peso da sua segunda nota? "))

media = (nota1 * peso1 + nota2 * peso2) / (peso1 + peso2)

print(f"Sua média é: {media:.2f}")

if media == 10:
    print("Média igual a 10!")
else:
    print(f"Média calculada: {media:.2f}")